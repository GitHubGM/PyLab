import unittest
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from packages import valid_pin


class PackageTests(unittest.TestCase):
    def test_strict_identifiers(self):
        self.assertTrue(valid_pin("my-package", "1.2.0"))
        for invalid in [
            "https://x",
            "-r",
            "../wheel",
            "foo@bar",
            "rich;echo",
            "rich[extra]",
        ]:
            self.assertFalse(valid_pin(invalid, "1.0"))
        for invalid in ["--target", ">=1.0", "1.*", "file:///tmp", "1.2\n"]:
            self.assertFalse(valid_pin("rich", invalid))
