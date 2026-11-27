import json
import os
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from engine import options, run, validate, volume_name


class Policy(unittest.TestCase):
    def test_container_configuration(self):
        args = options("test")
        for flag, value in [
            ("--network", "none"),
            ("--user", "65534:65534"),
            ("--cap-drop", "ALL"),
            ("--pids-limit", "32"),
            ("--memory", "384m"),
            ("--security-opt", "no-new-privileges"),
        ]:
            self.assertEqual(args[args.index(flag) + 1], value)
        for flag in ["--read-only", "--tmpfs", "--cpus", "--memory-swap"]:
            self.assertIn(flag, args)
        self.assertNotIn("docker.sock", str(args))

    def test_only_workspace_paths_and_generated_volumes(self):
        for name in ["../x.py", "/etc/passwd", "-v", "sub/x.py"]:
            with self.assertRaises(ValueError):
                validate({"files": {"main.py": "", "%s" % name: ""}})
        with self.assertRaises(ValueError):
            volume_name("/:/host")


@unittest.skipUnless(
    os.environ.get("PYLAB_LIVE_SANDBOX") == "1", "requires dedicated Docker daemon"
)
class Isolation(unittest.TestCase):
    def invoke(self, source):
        return run({"payload": {"files": {"main.py": source}}, "seconds": 5})

    def test_timeout(self):
        self.assertEqual(self.invoke("while True: pass")["status"], "timeout")

    def test_memory_limit(self):
        self.assertEqual(
            self.invoke("value = bytearray(512 * 1024**2)")["status"], "memory_limit"
        )

    def test_process_limit(self):
        source = """import subprocess
children = []
try:
    for i in range(40):
        children.append(subprocess.Popen(['sleep', '2']))
except BlockingIOError:
    print('limited')
finally:
    for child in children:
        child.terminate()
"""
        self.assertEqual(self.invoke(source)["out"].strip(), "limited")

    def test_huge_output(self):
        self.assertEqual(self.invoke("print('z' * 70000)")["status"], "output_limit")

    def test_network(self):
        self.assertEqual(
            self.invoke("import socket\nsocket.create_connection(('192.0.2.1',80), 1)")[
                "status"
            ],
            "runtime_error",
        )

    def test_readonly(self):
        self.assertEqual(
            self.invoke("open('/opt/example','w')")["status"], "runtime_error"
        )

    def test_hidden_absent(self):
        self.assertEqual(
            self.invoke(
                "open('/srv/course/week-01-basics/lab/tests_hidden/cases.json')"
            )["status"],
            "runtime_error",
        )
