"""HTTP boundary tests with an isolated database. RQ and Docker have separate live suites."""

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
