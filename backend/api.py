import io
import os
import re
import zipfile
from datetime import datetime
from fastapi import Depends, FastAPI, Request, Response
from fastapi.responses import JSONResponse
from functools import lru_cache
from sqlalchemy import func, select
from sqlalchemy.exc import IntegrityError
from . import auth
from .auth import current, database, fail, teacher
from .catalog import (
    assignment, outline, result_labels, starter, translated_material, weeks,
)
from .models import Draft, Job, Policy, Read, Setting, User, now

app = FastAPI(title="KodDapter", docs_url=None, redoc_url=None)


@lru_cache
def rate_store():
    from redis import Redis

    return Redis.from_url(os.environ.get("REDIS_URL", "redis://redis:6379/0"))


@app.exception_handler(ValueError)
async def invalid(request, exc):
    return JSONResponse({"detail": "invalid_input"}, status_code=422)


@app.exception_handler(IntegrityError)
async def conflict(request, exc):
    return JSONResponse({"detail": "conflict"}, status_code=409)


def limited(key, count, ttl):
    hits = rate_store().eval(
        "local n=redis.call('INCR',KEYS[1]); if n==1 then redis.call('EXPIRE',KEYS[1],ARGV[1]) end; return n",
        1,
        key,
        ttl,
    )
    if hits > count:
        fail(429, "rate_limit")


@app.middleware("http")
async def mutation_guard(request, call_next):
    if (
        request.method not in {"GET", "HEAD", "OPTIONS"}
        and request.headers.get("X-PyLab") != "1"
    ):
        return JSONResponse({"detail": "csrf_failed"}, status_code=403)
    return await call_next(request)


def enabled(db):
    setting = db.get(Setting, "registration")
    return setting.value if setting else True


@app.get("/api/settings")
def settings(db=Depends(database), translations: bool = False):
    return {
        "registration": enabled(db),
        "syllabus": [outline(n, translations) for n in weeks()],
    }


@app.post("/api/auth/{action}")
def auth_action(
    action: str, data: dict, request: Request, response: Response, db=Depends(database)
):
    limited("auth:" + request.headers.get("X-Real-IP", request.client.host), 40, 300)
    if not isinstance(data.get("name"), str) or not isinstance(
        data.get("password"), str
    ):
        fail(422, "invalid_credentials")
    name = auth.credentials(data["name"], data["password"])
    password = data["password"]
    limited("account:" + name, 15, 300)
    user = db.scalar(select(User).where(User.name == name))
    if action == "register":
        if not enabled(db):
            fail(403, "registration_closed")
        if user:
            fail(409, "name_taken")
        user = User(name=name, password=auth.hasher.hash(password))
        db.add(user)
        db.flush()
    elif action == "login":
        valid = auth.login_ok(user.password if user else auth.DUMMY, password)
        if not valid or not user or not user.active:
            fail(401, "login_failed")
    else:
        fail(404, "unknown_action")
    return auth.issue(db, user, response)


@app.get("/api/me")
def me(request: Request, user=Depends(current)):
    return {
        "id": user.id,
        "name": user.name,
        "teacher": user.teacher,
        "csrf": request.state.session.csrf,
    }


@app.post("/api/logout")
def logout(
    request: Request, response: Response, user=Depends(current), db=Depends(database)
):
    db.delete(request.state.session)
    db.commit()
    response.delete_cookie(
        "__Host-pylab", secure=True, httponly=True, samesite="strict"
    )
    return {"ok": True}


def lock_user(db, uid):
    return db.scalar(select(User).where(User.id == uid).with_for_update())


def draft(db, user, work):
    assignment(work)
    lock_user(db, user.id)
    row = db.get(Draft, (user.id, work))
    if row is None:
        row = Draft(user_id=user.id, work=work, files=starter(work))
        db.add(row)
        db.flush()
    return row


def best_scores(db, uid):
    return dict(
        db.execute(
            select(Job.work, func.max(Job.score))
            .where(Job.user_id == uid, Job.action == "submit")
            .group_by(Job.work)
        ).all()
    )


@app.get("/api/course")
def course(user=Depends(current), db=Depends(database), translations: bool = False):
    read = set(db.scalars(select(Read.week).where(Read.user_id == user.id)))
    best = best_scores(db, user.id)
    return [
        dict(
            meta,
            **outline(n, translations),
            read=n in read,
            practice=best.get(f"{n:02}-practice"),
            lab=best.get(f"{n:02}-lab"),
        )
        for n, (_, meta) in weeks().items()
    ]


@app.get("/api/lecture/{week}")
def lecture(week: int, user=Depends(current), translations: bool = False):
    if week not in weeks():
        fail(404, "unknown_work")
    lesson = {"text": (weeks()[week][0] / "lecture.md").read_text(encoding="utf8")}
    if translations:
        lesson["translations"] = translated_material(week, "lecture.md")
    return lesson


@app.post("/api/lecture/{week}/read")
def mark(week: int, user=Depends(current), db=Depends(database)):
    if week not in weeks():
        fail(404, "unknown_work")
    lock_user(db, user.id)
    db.merge(Read(user_id=user.id, week=week))
    db.commit()
    return {"ok": True}


@app.get("/api/work/{work}")
def workspace(
    work: str, user=Depends(current), db=Depends(database), translations: bool = False
):
    row = draft(db, user, work)
    policy = db.get(Policy, work)
    db.commit()
    data = {
        "files": row.files,
        "revision": row.revision,
        "packages": row.packages,
        "installed": row.resolved or row.packages,
        "required_packages": weeks()[int(work[:2])][1]["required_packages"],
        "deadline": policy.deadline if policy else None,
        "penalty": policy.penalty if policy else 0,
        "task": (assignment(work) / "task.md").read_text(encoding="utf8"),
    }
    if translations:
        data["translations"] = translated_material(int(work[:2]), work[3:] + ".md")
    return data


def checked_files(files):
    if (
        not isinstance(files, dict)
        or "main.py" not in files
        or len(files) > 16
        or any(
            not re.fullmatch(r"[A-Za-z][A-Za-z0-9_]{0,44}\.(py|json|csv|txt)", k)
            or not isinstance(v, str)
            for k, v in files.items()
        )
        or sum(len(v.encode()) for v in files.values()) > 48000
    ):
        fail(422, "invalid_files")
    return files


@app.put("/api/work/{work}")
def save(work: str, data: dict, user=Depends(current), db=Depends(database)):
    row = draft(db, user, work)
    if data.get("revision") != row.revision:
        fail(409, "stale_draft")
    row.files = starter(work) if data.get("reset") else checked_files(data.get("files"))
    row.revision += 1
    db.commit()
    return {"revision": row.revision, "files": row.files}


@app.get("/api/work/{work}/zip")
def archive(work: str, user=Depends(current), db=Depends(database)):
    row = draft(db, user, work)
    stream = io.BytesIO()
    with zipfile.ZipFile(stream, "w", compression=zipfile.ZIP_DEFLATED) as bundle:
        for name, code in row.files.items():
            bundle.writestr(name, code)
    return Response(
        stream.getvalue(),
        media_type="application/zip",
        headers={"Content-Disposition": f'attachment; filename="{work}.zip"'},
    )


def admit(db, user):
    lock_user(db, user.id)
    pending = db.scalar(
        select(func.count(Job.id)).where(
            Job.user_id == user.id, Job.status.in_(["queued", "dispatched", "running"])
        )
    )
    if pending >= 3:
        fail(429, "queue_full")


def describe(job):
    result = job.result
    if result and result.get("tests"):
        result = dict(result, test_labels=result_labels(job.work, result["tests"]))
    return {
        "id": job.id,
        "work": job.work,
        "user_id": job.user_id,
        "action": job.action,
        "status": job.status,
        "created": job.created,
        "score": job.score,
        "result": result,
    }


@app.post("/api/work/{work}/jobs")
def queue(work: str, data: dict, user=Depends(current), db=Depends(database)):
    row = draft(db, user, work)
    admit(db, user)
    action = data.get("action")
    if action not in {"run", "check", "submit", "example"}:
        fail(422, "unknown_action")
    files = checked_files(data.get("files", row.files))
    stdin = data.get("stdin", "")
    if not isinstance(stdin, str) or len(stdin.encode()) > 8000:
        fail(422, "invalid_input")
    policy = db.get(Policy, work)
    job = Job(
        user_id=user.id,
        work=work,
        action=action,
        snapshot=files,
        environment=row.environment,
        parameters={"stdin": stdin},
        penalty=(
            policy.penalty
            if policy and policy.deadline and now() > policy.deadline
            else 0
        ),
    )
    db.add(job)
    db.commit()
    return describe(job)


@app.get("/api/jobs/{jid}")
def result(jid: int, user=Depends(current), db=Depends(database)):
    job = db.get(Job, jid)
    if not job or (job.user_id != user.id and not user.teacher):
        fail(404, "unknown_job")
    return dict(describe(job), snapshot=job.snapshot)


@app.get("/api/work/{work}/history")
def history(work: str, user=Depends(current), db=Depends(database)):
    return [
        describe(j)
        for j in db.scalars(
            select(Job)
            .where(Job.user_id == user.id, Job.work == work, Job.action == "submit")
            .order_by(Job.id.desc())
        )
    ]


from . import library, admin

app.include_router(library.router)
app.include_router(admin.router)
