import unittest
from scripts.validate_course import validate


class CourseTests(unittest.TestCase):
    def test_all_weeks(self):
        for week in range(1, 16):
            with self.subTest(week=week):
                validate(week)
