"""Validate trusted repository content only. Never point this at uploaded student source."""

import argparse
import ast
from contextlib import redirect_stdout
import io
import json
import os
from pathlib import Path
import re
import runpy
import sys
import tempfile
from unittest.mock import patch
import yaml

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from backend.catalog import COURSE, cases, starter, weeks
from backend.grading import billing_observation, equivalent, mutation, suite_outcome


def validate(week):
    path, meta = weeks()[week]
    for field in ["title", "objectives", "points", "required_packages", "time_limit"]:
        assert field in meta, (path, field)
    pins = set(
        (ROOT / "course-requirements.txt").read_text(encoding="utf8").splitlines()
    )
    assert set(meta["required_packages"]) <= pins and len(meta["objectives"]) >= 3
    lecture = (path / "lecture.md").read_text(encoding="utf8")
    prose = re.sub(r"```.*?```", "", lecture, flags=re.S)
    words = len(re.findall(r"\b[\w'-]+\b", prose))
    assert 1500 <= words <= 2500, (path, words)
    for heading in [
        "Learning objectives",
        "Common mistakes",
        "Summary",
        "Self-check questions",
    ]:
        assert "## " + heading in lecture, (path, heading)
    examples = re.findall(r"```python\n(.*?)\n```", lecture, re.S)
    assert len(examples) >= 5 and len(re.findall(r"^\d+\. .*\?$", lecture, re.M)) >= 5
    with tempfile.TemporaryDirectory() as temp:
        old = os.getcwd()
        os.chdir(temp)
        try:
            for example in examples:
                with redirect_stdout(io.StringIO()), patch(
                    "builtins.input", return_value="4"
                ):
                    exec(
                        compile(example, "<instructor example>", "exec"),
                        {"__name__": "__main__"},
                    )
        finally:
            os.chdir(old)
    total = 0
    for kind in ["practice", "lab"]:
        folder = path / kind
        assert len((folder / "task.md").read_text(encoding="utf8")) > 300
        items = list(cases(f"{week:02}-{kind}", True))
        assert all(
            r["category"] and r["weight"] > 0 and isinstance(r["args"], list)
            for _, r in items
        )
        assert all(
            (folder / mode / "main.py").is_file() for mode in ["starter", "solution"]
        )
        assert len({r["name"] for _, r in items}) == len(items)
        if kind == "practice":
            functions = {r["function"] for _, r in items}
            assert len(functions) == 4
            assert all(
                sum(r["function"] == f for _, r in items) >= 3 for f in functions
            )
        else:
            assert (
                len(items) >= 10
                and sum(v == "hidden" for v, _ in items) / len(items) >= 0.4
            )
        assert meta["points"][kind] == (10 if kind == "practice" else 20)
        for mode in ["solution", "starter"]:
            source = folder / mode
            with tempfile.TemporaryDirectory() as temp:
                import shutil

                for file in source.iterdir():
                    if file.is_file():
                        shutil.copy(file, temp)
                old = os.getcwd()
                os.chdir(temp)
                sys.path.insert(0, temp)
                try:
                    passed = set()
                    failed = set()
                    for _, r in items:
                        namespace = runpy.run_path(
                            str(Path(temp) / "main.py"), run_name="instructor_fixture"
                        )
                        try:
                            value = namespace[r["function"]](*r["args"])
                            ok = (
                                mutation(value, r["variant"])
                                if "variant" in r
                                else equivalent(value, r["expected"])
                            )
                        except Exception:
                            if mode == "solution":
                                raise
                            ok = False
                        (passed if ok else failed).add(r["function"])
                        if mode == "solution":
                            assert ok, (week, kind, r["name"], value, r)
                            if "variant" in r:
                                from sandbox.suite import run_suite

                                observations = [
                                    (n, billing_observation(n, r["variant"]))
                                    for n, _ in value
                                ]
                                with redirect_stdout(io.StringIO()):
                                    report = run_suite(observations)
                                assert suite_outcome(report, r["variant"]), (
                                    week,
                                    r["name"],
                                    report,
                                )
                    if mode == "starter":
                        assert failed == {r["function"] for _, r in items}, (
                            week,
                            kind,
                            "starter solves an exercise",
                        )
                finally:
                    os.chdir(old)
                    sys.path.pop(0)
                    for file in source.glob("*.py"):
                        sys.modules.pop(file.stem, None)
        total += len(items)
    return words, len(examples), total


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("weeks", nargs="*", type=int)
    args = parser.parse_args()
    selected = args.weeks or list(range(1, 16))
    for n in selected:
        w, e, c = validate(n)
        print(
            f"Week {n:02}: {w} prose words, {e} runnable examples, {c} cases verified against solution and starter"
        )


if __name__ == "__main__":
    main()
