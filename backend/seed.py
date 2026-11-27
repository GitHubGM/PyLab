import os
from sqlalchemy import select
from .auth import credentials, hasher
from .models import DB, Package, User

PINS = {
    "rich": "13.9.4",
    "pytest": "8.3.5",
    "requests": "2.32.3",
    "numpy": "2.2.6",
    "pandas": "2.2.3",
    "matplotlib": "3.10.1",
}


def seed():
    with DB.begin() as db:
        for name, key in [
            ("teacher", "TEACHER_PASSWORD"),
            ("demo", "STUDENT_PASSWORD"),
        ]:
            password = os.environ[key]
            credentials(name, password)
            if not db.scalar(select(User).where(User.name == name)):
                db.add(
                    User(
                        name=name,
                        password=hasher.hash(password),
                        teacher=name == "teacher",
                    )
                )
        for name, version in PINS.items():
            if not db.get(Package, name):
                db.add(Package(name=name, version=version))


if __name__ == "__main__":
    seed()
