"""Validate trusted repository content only. Never point this at uploaded student source."""

import argparse
import ast
from collections import Counter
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
from backend.catalog import TRANSLATED_LANGUAGES, cases, weeks
from backend.grading import billing_observation, equivalent, mutation, suite_outcome


def prose_words(prose):
    return len(re.findall(r"\b[\w'-]+\b", prose))


def validate_translations(path, meta, visible_labels):
    """Compare the learner-facing editions with the shared executable course."""
    for locale in TRANSLATED_LANGUAGES:
        edition = path / "i18n" / locale
        localized = json.loads((edition / "meta.json").read_text(encoding="utf8"))
        assert set(localized) == {"title", "objectives"}, edition
        assert isinstance(localized["title"], str) and localized["title"].strip(), edition
        assert isinstance(localized["objectives"], list), edition
        objectives = localized["objectives"]
        assert len(objectives) == len(meta["objectives"]), edition
        assert all(isinstance(item, str) and item.strip() for item in objectives), edition
        labels = json.loads((edition / "labels.json").read_text(encoding="utf8"))
        assert labels.keys() == visible_labels, (edition, labels.keys() ^ visible_labels)
        assert all(isinstance(text, str) and text.strip() for text in labels.values()), edition

        for document, source in (
            ("lecture.md", path / "lecture.md"),
            ("practice.md", path / "practice" / "task.md"),
            ("lab.md", path / "lab" / "task.md"),
        ):
            target = edition / document
            original = source.read_text(encoding="utf8")
            translated = target.read_text(encoding="utf8")
            blocks = r"(?ms)^```[^\n]*\n.*?^```[ \t]*$"
            assert re.findall(blocks, translated) == re.findall(blocks, original), (
                target, "changed runnable example",
            )
            prose = re.sub(blocks, "", translated)
            english = re.sub(blocks, "", original)
            assert re.search(r"[А-Яа-я]", prose), (target, "missing translated prose")
            if document == "lecture.md":
                count = prose_words(prose)
                assert 1500 <= count <= 2500, (target, count, "prose words")
            spans = r"`([^`\n]+)`"
            expected_spans = Counter(re.findall(spans, english))
            missing = expected_spans - Counter(re.findall(spans, prose))
            assert not missing, (target, "missing interface or literal", missing)
            for pattern in (r"(?m)^#{1,3} ", r"(?m)^\d+\. "):
                required = Counter(re.findall(pattern, english))
                assert not (required - Counter(re.findall(pattern, prose))), (
                    target, "missing section or question",
                )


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
    words = prose_words(prose)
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
    visible_labels = set()
    for kind in ["practice", "lab"]:
        folder = path / kind
        assert len((folder / "task.md").read_text(encoding="utf8")) > 300
        items = list(cases(f"{week:02}-{kind}", True))
        visible_labels.update(case["category"] for _, case in items)
        visible_labels.update(case["name"] for visibility, case in items if visibility == "public")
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
    validate_translations(path, meta, visible_labels)
    return words, len(examples), total


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("weeks", nargs="*", type=int)
    args = parser.parse_args()
    selected = args.weeks or list(range(1, 16))
    for n in selected:
        w, e, c = validate(n)
        print(
            f"Week {n:02}: {w} English prose words, {e} runnable examples, {c} cases; "
            "solution, starter and both translated editions verified"
        )


if __name__ == "__main__":
    main()
