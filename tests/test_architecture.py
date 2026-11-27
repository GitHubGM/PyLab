from pathlib import Path
import unittest
import yaml

ROOT = Path(__file__).resolve().parents[1]


class ArchitectureTests(unittest.TestCase):
    def test_worker_starts_with_the_pinned_rq_serializer(self):
        services = yaml.safe_load((ROOT / "compose.yaml").read_text())["services"]
        command = services["worker"]["command"]
        self.assertEqual(command[command.index("--serializer") + 1], "rq.serializers.JSONSerializer")
        self.assertEqual(command[-1], "pylab")

    def test_only_runner_has_socket(self):
        services = yaml.safe_load((ROOT / "compose.yaml").read_text())["services"]
        self.assertEqual(
            [n for n, s in services.items() if "docker.sock" in str(s)], ["runner"]
        )
        self.assertFalse(any("ports" in s for n, s in services.items() if n != "web"))
