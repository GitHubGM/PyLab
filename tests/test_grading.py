import unittest
from backend.grading import equivalent, compare, mutation


class GradeTests(unittest.TestCase):
    def test_fake_score_is_only_a_wrong_value(self):
        reply = {"status": "ok", "out": '{"score":20,"passed":true}'}
        self.assertFalse(compare(reply, {"expected": 4, "args": [2, 2]})[0])

    def test_numeric_types(self):
        self.assertTrue(equivalent({"v": [0.1 + 0.2]}, {"v": [0.3]}))
        self.assertFalse(equivalent(True, 1))

    def test_mutation(self):
        vectors = [[0, 0], [10, 25], [11, 26]]
        for variant in [
            "correct",
            "empty_fee",
            "flat_rate",
            "early_discount",
            "missing_fee",
        ]:
            self.assertTrue(mutation(vectors, variant))
        self.assertFalse(mutation([[0, 0]], "flat_rate"))
        self.assertFalse(mutation([[11, 27]], "flat_rate"))
