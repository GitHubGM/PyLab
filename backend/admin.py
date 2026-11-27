import csv
import io
from datetime import datetime
from fastapi import APIRouter, Depends
from fastapi.responses import Response
from sqlalchemy import select
from .api import admit, best_scores, describe, enabled
from .auth import credentials, database, fail, hasher, teacher
from .catalog import assignment, weeks
from .library import pin
from .models import DB, Job, Package, Policy, Request, Setting, User

router = APIRouter(prefix="/api/admin", dependencies=[Depends(teacher)])


@router.get("")
def dashboard(page: int = 0, db=Depends(database)):
    return {
        "registration": enabled(db),
        "students": [
            {"id": u.id, "name": u.name, "active": u.active}
            for u in db.scalars(
                select(User).where(User.teacher == False).order_by(User.name)
            )
        ],
        "jobs": [
            describe(j)
            for j in db.scalars(
                select(Job)
                .where(Job.action == "submit")
                .order_by(Job.id.desc())
                .offset(max(0, page) * 50)
                .limit(50)
            )
        ],
        "packages": {p.name: p.version for p in db.scalars(select(Package))},
        "requests": [
            {
                "id": r.id,
                "name": r.name,
                "version": r.version,
                "user_id": r.user_id,
                "status": r.status,
            }
            for r in db.scalars(select(Request).order_by(Request.id.desc()))
        ],
        "policies": {
            p.work: {"deadline": p.deadline, "penalty": p.penalty}
            for p in db.scalars(select(Policy))
        },
    }


@router.post("/registration")
def toggle(data: dict, db=Depends(database)):
    db.merge(Setting(key="registration", value=bool(data["enabled"])))
    db.commit()
    return {"ok": True}


@router.post("/students")
def student(data: dict, db=Depends(database)):
    if "id" in data:
        u = db.get(User, int(data["id"]))
        if not u or u.teacher:
            fail(404, "invalid_input")
        u.active = bool(data["active"])
        if not u.active:
            from sqlalchemy import delete
            from .models import Session

            db.execute(delete(Session).where(Session.user_id == u.id))
    else:
        name = credentials(data["name"], data["password"])
        db.add(User(name=name, password=hasher.hash(data["password"])))
    db.commit()
    return {"ok": True}


@router.post("/policy")
def policy(data: dict, db=Depends(database)):
    work = data["work"]
    assignment(work)
    deadline = (
        datetime.fromisoformat(data["deadline"].replace("Z", "+00:00"))
        if data.get("deadline")
        else None
    )
    penalty = float(data["penalty"])
    if not 0 <= penalty <= 100 or deadline and not deadline.tzinfo:
        fail(422, "invalid_input")
    db.merge(Policy(work=work, deadline=deadline, penalty=penalty))
    db.commit()
    return {"ok": True}


@router.post("/packages")
def allow(data: dict, db=Depends(database)):
    name, version = data["name"], data["version"]
    pin(name, version)
    if data.get("remove"):
        item = db.get(Package, name)
        if item:
            db.delete(item)
    else:
        db.merge(Package(name=name, version=version))
    db.commit()
    return {"ok": True}


@router.post("/requests/{rid}")
def decision(rid: int, data: dict, db=Depends(database)):
    r = db.get(Request, rid, with_for_update=True)
    if not r or r.status != "pending":
        fail(409, "conflict")
    r.status = "approved" if data.get("approve") else "rejected"
    if r.status == "approved":
        db.merge(Package(name=r.name, version=r.version))
    db.commit()
    return {"ok": True}


@router.post("/regrade/{jid}")
def regrade(jid: int, db=Depends(database)):
    j = db.get(Job, jid)
    if not j or j.action != "submit":
        fail(404, "unknown_job")
    admit(db, db.get(User, j.user_id))
    retry = Job(
        user_id=j.user_id,
        work=j.work,
        action="submit",
        snapshot=j.snapshot,
        environment=j.environment,
        parameters=dict(j.parameters, regrade_of=j.id),
        penalty=j.penalty,
    )
    db.add(retry)
    db.commit()
    return describe(retry)


@router.get("/gradebook")
def export(db=Depends(database)):
    stream = io.StringIO(newline="")
    writer = csv.writer(stream)
    keys = [f"{n:02}-{kind}" for n in weeks() for kind in ["practice", "lab"]]
    writer.writerow(["Student", *keys, "Total"])
    for user in db.scalars(
        select(User).where(User.teacher == False).order_by(User.name)
    ):
        scores = best_scores(db, user.id)
        writer.writerow(
            [
                user.name,
                *[scores.get(k) for k in keys],
                round(sum(v or 0 for v in scores.values()), 2),
            ]
        )
    return Response(
        stream.getvalue(),
        media_type="text/csv",
        headers={"Content-Disposition": 'attachment; filename="gradebook.csv"'},
    )
