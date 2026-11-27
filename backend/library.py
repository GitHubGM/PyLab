import re
from fastapi import APIRouter, Depends
from fastapi.responses import PlainTextResponse
from sqlalchemy import select
from .auth import current, database, fail
from .models import Job, Package, Request
from .api import admit, describe, draft

router = APIRouter(prefix="/api")


def pin(name, version):
    if (
        not isinstance(name, str)
        or len(name) > 60
        or not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", name)
        or not isinstance(version, str)
        or not re.fullmatch(
            r"(?:0|[1-9][0-9]{0,5})(?:\.(?:0|[1-9][0-9]{0,5})){1,3}", version
        )
    ):
        fail(422, "invalid_package")


@router.get("/packages")
def packages(name: str = "", user=Depends(current), db=Depends(database)):
    return {
        p.name: p.version
        for p in db.scalars(select(Package).where(Package.name == name))
    }


@router.post("/requests")
def request(data: dict, user=Depends(current), db=Depends(database)):
    name, version = data.get("name"), data.get("version")
    pin(name, version)
    db.add(Request(user_id=user.id, name=name, version=version))
    db.commit()
    return {"ok": True}


@router.get("/work/{work}/requirements", response_class=PlainTextResponse)
def requirements(work: str, user=Depends(current), db=Depends(database)):
    row = draft(db, user, work)
    pins = row.resolved or row.packages
    return PlainTextResponse(
        "".join(f"{n}=={v}\n" for n, v in sorted(pins.items())),
        headers={"Content-Disposition": 'attachment; filename="requirements.txt"'},
    )


@router.post("/work/{work}/packages")
def change(work: str, data: dict, user=Depends(current), db=Depends(database)):
    row = draft(db, user, work)
    admit(db, user)
    name = data.get("name")
    allowed = db.get(Package, name) if isinstance(name, str) else None
    action = data.get("action")
    if action == "install":
        if not allowed:
            fail(422, "not_allowed")
        version = data.get("version") or allowed.version
        pin(name, version)
        if version != allowed.version:
            fail(422, "not_allowed")
    elif action == "uninstall" and name in row.packages:
        version = row.packages[name]
        pin(name, version)
    else:
        fail(422, "invalid_package")
    job = Job(
        user_id=user.id,
        work=work,
        action=action,
        snapshot={},
        parameters={"name": name, "version": version},
    )
    db.add(job)
    db.commit()
    return describe(job)
