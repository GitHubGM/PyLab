import hashlib
import re
import secrets
from datetime import timedelta
from argon2 import PasswordHasher
from argon2.exceptions import VerificationError
from fastapi import Depends, HTTPException, Request, Response
from sqlalchemy import select
from .models import DB, User, Session, now

hasher = PasswordHasher()
DUMMY = hasher.hash(secrets.token_urlsafe(24))


def fail(code, key):
    raise HTTPException(code, key)


def database():
    with DB() as db:
        yield db


def digest(value):
    return hashlib.sha256(value.encode()).hexdigest()


def credentials(name, password):
    if (
        not re.fullmatch(r"[A-Za-z0-9_][A-Za-z0-9_.-]{2,39}", name)
        or not 12 <= len(password) <= 128
    ):
        fail(422, "invalid_credentials")
    return name.lower()


def login_ok(encoded, password):
    try:
        return hasher.verify(encoded, password)
    except VerificationError:
        return False


def issue(db, user, response):
    token, csrf = secrets.token_urlsafe(32), secrets.token_urlsafe(32)
    db.add(
        Session(
            token=digest(token),
            user_id=user.id,
            csrf=csrf,
            expires=now() + timedelta(hours=12),
        )
    )
    db.commit()
    response.set_cookie(
        "__Host-pylab",
        token,
        secure=True,
        httponly=True,
        samesite="strict",
        max_age=43200,
    )
    return {"id": user.id, "name": user.name, "teacher": user.teacher, "csrf": csrf}


def current(request: Request, db=Depends(database)):
    session = db.scalar(
        select(Session).where(
            Session.token == digest(request.cookies.get("__Host-pylab", "")),
            Session.expires > now(),
        )
    )
    if not session:
        fail(401, "sign_in_required")
    user = db.get(User, session.user_id)
    if not user or not user.active:
        fail(401, "sign_in_required")
    if request.method not in {"GET", "HEAD"} and not secrets.compare_digest(
        request.headers.get("X-CSRF", ""), session.csrf
    ):
        fail(403, "csrf_failed")
    request.state.session = session
    return user


def teacher(user=Depends(current)):
    if not user.teacher:
        fail(403, "teacher_required")
    return user
