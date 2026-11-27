import os
from datetime import datetime, timezone
from sqlalchemy import (
    Boolean,
    DateTime,
    Float,
    ForeignKey,
    Integer,
    JSON,
    String,
    UniqueConstraint,
    create_engine,
)
from sqlalchemy.engine import URL
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, sessionmaker


def now():
    return datetime.now(timezone.utc)


class Base(DeclarativeBase):
    pass


class User(Base):
    __tablename__ = "users"
    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(40), unique=True)
    password: Mapped[str]
    teacher: Mapped[bool] = mapped_column(default=False)
    active: Mapped[bool] = mapped_column(default=True)


class Session(Base):
    __tablename__ = "sessions"
    token: Mapped[str] = mapped_column(String(64), primary_key=True)
    user_id: Mapped[int] = mapped_column(ForeignKey("users.id"), index=True)
    csrf: Mapped[str]
    expires: Mapped[datetime] = mapped_column(DateTime(timezone=True))


class Setting(Base):
    __tablename__ = "settings"
    key: Mapped[str] = mapped_column(primary_key=True)
    value: Mapped[bool]


class Read(Base):
    __tablename__ = "reads"
    user_id: Mapped[int] = mapped_column(ForeignKey("users.id"), primary_key=True)
    week: Mapped[int] = mapped_column(primary_key=True)


class Draft(Base):
    __tablename__ = "drafts"
    user_id: Mapped[int] = mapped_column(ForeignKey("users.id"), primary_key=True)
    work: Mapped[str] = mapped_column(primary_key=True)
    files: Mapped[dict] = mapped_column(JSON)
    revision: Mapped[int] = mapped_column(default=0)
    packages: Mapped[dict] = mapped_column(JSON, default=dict)
    resolved: Mapped[dict] = mapped_column(JSON, default=dict)
    environment: Mapped[str | None]


class Package(Base):
    __tablename__ = "packages"
    name: Mapped[str] = mapped_column(primary_key=True)
    version: Mapped[str]


class Request(Base):
    __tablename__ = "requests"
    id: Mapped[int] = mapped_column(primary_key=True)
    user_id: Mapped[int] = mapped_column(ForeignKey("users.id"))
    name: Mapped[str]
    version: Mapped[str]
    status: Mapped[str] = mapped_column(default="pending")


class Policy(Base):
    __tablename__ = "policies"
    work: Mapped[str] = mapped_column(primary_key=True)
    deadline: Mapped[datetime | None] = mapped_column(DateTime(timezone=True))
    penalty: Mapped[float] = mapped_column(default=0)


class Job(Base):
    __tablename__ = "jobs"
    id: Mapped[int] = mapped_column(primary_key=True)
    user_id: Mapped[int] = mapped_column(ForeignKey("users.id"), index=True)
    work: Mapped[str] = mapped_column(index=True)
    action: Mapped[str]
    created: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=now)
    status: Mapped[str] = mapped_column(default="queued", index=True)
    snapshot: Mapped[dict] = mapped_column(JSON)
    environment: Mapped[str | None]
    parameters: Mapped[dict] = mapped_column(JSON, default=dict)
    penalty: Mapped[float] = mapped_column(default=0)
    result: Mapped[dict] = mapped_column(JSON, default=dict)
    score: Mapped[float | None] = mapped_column(Float)


def database_url():
    return os.environ.get("DATABASE_URL") or URL.create(
        "postgresql+psycopg",
        username="pylab",
        password=os.environ["DB_PASSWORD"],
        host="db",
        database="pylab",
    )


engine = create_engine(database_url(), pool_pre_ping=True)
DB = sessionmaker(engine, expire_on_commit=False)
