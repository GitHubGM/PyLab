"""Exercise the production route functions against an isolated relational store."""

import csv
import io
import unittest
from sqlalchemy import create_engine
from sqlalchemy.orm import Session
from backend import admin, api
from backend.auth import fail
from backend.models import Base, User, Job, Read


class ServiceTests(unittest.TestCase):
    def setUp(self):
        self.engine = create_engine("sqlite://")
        Base.metadata.create_all(self.engine)
        self.db = Session(self.engine, expire_on_commit=False)
        self.user = User(name="learner", password="not-used-in-service-test")
        self.db.add(self.user)
        self.db.commit()

    def tearDown(self):
        self.db.close()
        self.engine.dispose()

    def test_snapshot_best_grade_and_csv(self):
        w = "01-lab"
        original = api.workspace(w, self.user, self.db)
        api.save(
            w,
            {"revision": original["revision"], "files": {"main.py": "value = 3"}},
            self.user,
            self.db,
        )
        first = api.queue(w, {"action": "submit"}, self.user, self.db)
        api.save(
            w, {"revision": 1, "files": {"main.py": "value = 4"}}, self.user, self.db
        )
        second = api.queue(w, {"action": "submit"}, self.user, self.db)
        for data, score in [(first, 18.5), (second, 6)]:
            j = self.db.get(Job, data["id"])
            j.status = "done"
            j.score = score
        self.db.commit()
        self.assertEqual(
            api.result(first["id"], self.user, self.db)["snapshot"],
            {"main.py": "value = 3"},
        )
        self.assertEqual(api.course(self.user, self.db)[0]["lab"], 18.5)
        rows = list(csv.reader(io.StringIO(admin.export(self.db).body.decode())))
        self.assertEqual(rows[1][rows[0].index(w)], "18.5")
        self.assertEqual(rows[1][-1], "18.5")
        rerun = admin.regrade(first["id"], self.db)
        self.assertEqual(
            self.db.get(Job, rerun["id"]).snapshot, {"main.py": "value = 3"}
        )

    def test_mark_read_and_reset(self):
        api.mark(1, self.user, self.db)
        api.mark(1, self.user, self.db)
        self.assertTrue(api.course(self.user, self.db)[0]["read"])
        original = api.workspace("01-lab", self.user, self.db)
        api.save(
            "01-lab", {"revision": 0, "files": {"main.py": "x = 7"}}, self.user, self.db
        )
        reset = api.save("01-lab", {"revision": 1, "reset": True}, self.user, self.db)
        self.assertEqual(reset["files"], original["files"])

    def test_registered_http_routes(self):
        paths = api.app.openapi()["paths"]
        for path in [
            "/api/admin/gradebook",
            "/api/work/{work}/packages",
            "/api/work/{work}/jobs",
            "/api/auth/{action}",
            "/api/lecture/{week}/read",
        ]:
            self.assertIn(path, paths)
