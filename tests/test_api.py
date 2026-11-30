"""HTTP boundary tests with an isolated database. RQ and Docker have separate live suites."""

from contextlib import contextmanager
import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool
from backend import api
from backend.auth import database, hasher
from backend.models import Base, User, Package


@pytest.fixture
def client(monkeypatch):
    engine = create_engine(
        "sqlite://", connect_args={"check_same_thread": False}, poolclass=StaticPool
    )
    sessions = sessionmaker(engine, expire_on_commit=False)
    Base.metadata.create_all(engine)

    def override():
        with sessions() as db:
            yield db

    api.app.dependency_overrides[database] = override
    monkeypatch.setattr(api, "limited", lambda *args: None)
    with sessions.begin() as db:
        db.add(
            User(name="prof", teacher=True, password=hasher.hash("professor-long-pass"))
        )
        db.add(Package(name="rich", version="13.9.4"))
    with TestClient(api.app, base_url="https://testserver") as http:
        http.headers["X-PyLab"] = "1"
        yield http
    api.app.dependency_overrides.clear()
    engine.dispose()


def test_guest_syllabus_exposes_only_course_outline(client):
    response = client.get("/api/settings")
    assert response.status_code == 200
    outline = response.json()["syllabus"]
    assert [row["week"] for row in outline] == list(range(1, 16))
    assert all(set(row) == {"week", "title", "objectives"} for row in outline)


def enter(client, name="learner", password="strong-password-123", action="register"):
    r = client.post("/api/auth/" + action, json={"name": name, "password": password})
    assert r.status_code == 200, r.text
    client.headers["X-CSRF"] = r.json()["csrf"]
    return r


def test_translated_course_endpoints_keep_canonical_material_and_drafts(client):
    params = {"translations": "true"}
    outline = client.get("/api/settings", params=params).json()["syllabus"]
    assert len(outline) == 15
    assert all(set(row["translations"]) == {"kk", "ru"} for row in outline)
    assert all(
        set(entry) == {"title", "objectives"}
        for row in outline for entry in row["translations"].values()
    )
    assert client.get("/api/lecture/1", params=params).status_code == 401
    enter(client)
    course = client.get("/api/course", params=params).json()
    assert course[0]["translations"] == outline[0]["translations"]
    for path, field in [
        ("/api/lecture/1", "text"),
        ("/api/work/01-practice", "task"),
        ("/api/work/01-lab", "task"),
    ]:
        canonical = client.get(path).json()
        localized = client.get(path, params=params).json()
        assert set(localized["translations"]) == {"kk", "ru"}
        assert len({canonical[field], *localized["translations"].values()}) == 3
        assert {key: value for key, value in localized.items() if key != "translations"} == canonical


def test_old_submission_only_translates_visible_feedback(client):
    enter(client)
    queued = client.post("/api/work/01-practice/jobs", json={"action": "submit"}).json()
    public = {"visibility": "public", "name": "Basket subtotal / worked example", "category": "Basket subtotal"}
    hidden = {"visibility": "hidden", "category": "Basket subtotal"}
    prior = {"status": "ok", "tests": [public, hidden]}
    with contextmanager(api.app.dependency_overrides[database])() as db:
        row = db.get(api.Job, queued["id"])
        row.status = "done"
        row.score = 10
        row.result = prior
        db.commit()
    feedback = client.get("/api/jobs/" + str(queued["id"])).json()
    assert feedback["score"] == 10
    assert feedback["result"]["tests"] == prior["tests"]
    labels = feedback["result"]["test_labels"]
    assert set(labels) == {public["name"], hidden["category"]}
    assert all(set(by_locale) == {"kk", "ru"} for by_locale in labels.values())
    assert client.get("/api/work/01-practice/history").json()[0]["result"] == feedback["result"]


def test_cookie_csrf_and_roles(client):
    r = enter(client)
    assert all(
        s in r.headers["set-cookie"].lower()
        for s in ("secure", "httponly", "samesite=strict")
    )
    assert client.get("/api/admin").status_code == 403
    assert (
        client.post("/api/lecture/1/read", headers={"X-CSRF": "wrong"}).status_code
        == 403
    )
    assert client.post("/api/lecture/1/read").is_success
    assert client.get("/api/course").json()[0]["read"]


def test_isolation_revision_and_limits(client):
    enter(client)
    url = "/api/work/01-practice"
    initial = client.get(url).json()
    assert client.put(
        url, json={"files": {"main.py": "x=7"}, "revision": initial["revision"]}
    ).is_success
    assert (
        client.put(
            url, json={"files": {"main.py": "x=9"}, "revision": initial["revision"]}
        ).status_code
        == 409
    )
    assert (
        client.put(
            url, json={"files": {"main.py": "", "../x.py": ""}, "revision": 1}
        ).status_code
        == 422
    )
    job = client.post(url + "/jobs", json={"action": "submit"}).json()
    for _ in range(2):
        assert client.post(url + "/jobs", json={"action": "check"}).is_success
    assert client.post(url + "/jobs", json={"action": "run"}).status_code == 429
    enter(client, "second_student")
    assert client.get("/api/jobs/" + str(job["id"])).status_code == 404
    assert client.get(url).json()["revision"] == 0


def test_allowlist_and_registration(client):
    enter(client)
    url = "/api/work/01-lab/packages"
    for name, version in [("bad", "1.0"), ("rich", "--target"), ("rich", "1.2")]:
        assert (
            client.post(
                url, json={"action": "install", "name": name, "version": version}
            ).status_code
            == 422
        )
    assert (
        client.post(url, json={"action": "install", "name": "rich"}).status_code == 200
    )
    assert (
        client.post(
            "/api/requests", json={"name": "../pkg", "version": "1.0"}
        ).status_code
        == 422
    )
    assert client.post(
        "/api/requests", json={"name": "attrs", "version": "25.1.0"}
    ).is_success
    enter(client, "prof", "professor-long-pass", "login")
    assert client.post("/api/admin/registration", json={"enabled": False}).is_success
    assert client.post("/api/admin/requests/1", json={"approve": True}).is_success
    assert client.get("/api/packages?name=attrs").json() == {"attrs": "25.1.0"}
    assert (
        client.post(
            "/api/auth/register",
            json={"name": "closed", "password": "new-long-password"},
        ).status_code
        == 403
    )
