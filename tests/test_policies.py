import unittest
from unittest.mock import patch
from backend.grading import grade
import json


class PolicyTests(unittest.TestCase):
    def test_ineffective_pytest_module_earns_no_mutant_credit(self):
        case = {
            "function": "test_vectors",
            "args": [],
            "name": "discount",
            "variant": "flat_rate",
            "category": "testing",
            "weight": 1,
        }
        vectors = [[0, 0], [11, 26]]
        with patch("backend.grading.cases", return_value=[("public", case)]):
            _, score = grade(
                "13-lab",
                True,
                lambda *args: {"status": "ok", "out": json.dumps(vectors)},
                run_suite=lambda obs: {
                    "status": "ok",
                    "out": '{"run":2,"failed":0,"errors":0,"exit":0}',
                },
            )
        self.assertEqual(score, 0)

    def test_weighted_penalty_and_hidden_feedback(self):
        cases = [
            (
                "public",
                {
                    "function": "f",
                    "args": [3],
                    "name": "small",
                    "category": "charge",
                    "expected": 6,
                    "weight": 1,
                },
            ),
            (
                "hidden",
                {
                    "function": "f",
                    "args": [7],
                    "name": "private",
                    "category": "boundary",
                    "expected": 14,
                    "weight": 3,
                },
            ),
        ]
        with patch("backend.grading.cases", return_value=cases):
            result, score = grade(
                "01-lab", True, lambda fn, args: {"status": "ok", "out": "6"}, 20
            )
        self.assertEqual(score, 4.0)
        self.assertEqual(
            result["tests"][1],
            {
                "visibility": "hidden",
                "category": "boundary",
                "passed": False,
                "status": "failed",
            },
        )

    def test_internal_error_has_no_numeric_grade(self):
        case = {
            "function": "f",
            "args": [],
            "weight": 1,
            "name": "a",
            "category": "basic",
            "expected": 0,
        }
        with patch("backend.grading.cases", return_value=[("public", case)]):
            result, score = grade(
                "01-practice", True, lambda fn, args: {"status": "internal_error"}
            )
        self.assertIsNone(score)
        self.assertEqual(result["status"], "internal_error")
