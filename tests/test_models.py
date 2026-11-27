import unittest
import os

os.environ.setdefault("DB_PASSWORD", "local")
from sqlalchemy import create_engine
from sqlalchemy.orm import Session

# Local checks can select SQLite without changing the deployed database.
from backend.models import Base, Job, User


class SchemaTests(unittest.TestCase):
    def test_snapshots_and_roles(self):
        engine = create_engine("sqlite://")
        Base.metadata.create_all(engine)
        with Session(engine) as db:
            u = User(name="sam", password="hash")
            db.add(u)
            db.flush()
            j = Job(
                user_id=u.id,
                work="01-lab",
                action="submit",
                snapshot={"main.py": "x=3"},
            )
            db.add(j)
            db.commit()
            self.assertFalse(u.teacher)
            self.assertEqual(j.snapshot, {"main.py": "x=3"})
            self.assertIsNone(j.score)
