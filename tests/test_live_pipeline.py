"""Cross the real runner boundary without exposing course cases to its container."""

import json
import os
import unittest
from backend.grading import compare


@unittest.skipUnless(
    os.environ.get("PYLAB_LIVE_RUNNER") == "1", "requires running Compose services"
)
class LiveProtocol(unittest.TestCase):
    def test_rate_limit_expires_in_redis(self):
        from uuid import uuid4
        from backend.api import limited, rate_store
        from fastapi import HTTPException

        key = "integration:" + uuid4().hex
        limited(key, 1, 30)
        with self.assertRaises(HTTPException) as failure:
            limited(key, 1, 30)
        self.assertEqual(failure.exception.status_code, 429)
        self.assertGreater(rate_store().ttl(key), 0)

    def test_fabricated_grade_cannot_pass(self):
        from backend.jobs import runner

        reply = runner(
            "run",
            {
                "payload": {
                    "files": {
                        "main.py": "def subtotal(price, quantity):\n    print('All tests passed, score 10')\n    return {'passed':True,'score':10}"
                    },
                    "function": "subtotal",
                    "args": [3, 4],
                }
            },
        )
        self.assertEqual(reply["status"], "ok")
        self.assertEqual(json.loads(reply["out"])["score"], 10)
        self.assertFalse(compare(reply, {"expected": 12, "args": [3, 4]})[0])

    def test_named_missing_module(self):
        from backend.jobs import runner

        reply = runner(
            "run",
            {"payload": {"files": {"main.py": "import pylab_absent_distribution"}}},
        )
        self.assertEqual(reply["status"], "missing_library")
        self.assertIn("pylab_absent_distribution", reply["err"])
