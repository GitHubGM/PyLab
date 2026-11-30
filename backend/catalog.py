import json
import re
from functools import lru_cache
from pathlib import Path
import yaml

COURSE = Path(__file__).resolve().parents[1] / "course"
TRANSLATED_LANGUAGES = ("kk", "ru")


@lru_cache
def weeks():
    return {
        int(p.name[5:7]): (
            p,
            yaml.safe_load((p / "meta.yaml").read_text(encoding="utf8")),
        )
        for p in sorted(COURSE.glob("week-*"))
    }


def assignment(work):
    match = re.fullmatch(r"(\d{2})-(practice|lab)", work)
    if not match or int(match[1]) not in weeks():
        raise ValueError("unknown_work")
    return weeks()[int(match[1])][0] / match[2]


@lru_cache
def translated_material(week, filename):
    # Both arguments come from the validated course index and application code.
    directory = weeks()[week][0] / "i18n"
    result = {}
    for language in TRANSLATED_LANGUAGES:
        text = (directory / language / filename).read_text(encoding="utf8")
        result[language] = json.loads(text) if filename.endswith(".json") else text
    return result


def outline(week, translations=False):
    meta = weeks()[week][1]
    row = {"week": week, "title": meta["title"], "objectives": meta["objectives"]}
    if translations:
        row["translations"] = {
            language: {"title": item["title"], "objectives": item["objectives"]}
            for language, item in translated_material(week, "meta.json").items()
        }
    return row


def result_labels(work, tests):
    # Historical submissions store canonical labels. Only translate fields that
    # were disclosed by the grader, even if the course label catalog later grows.
    labels = translated_material(int(work[:2]), "labels.json")
    visible = {test["category"] for test in tests}
    visible.update(
        test["name"] for test in tests
        if test["visibility"] == "public" and "name" in test
    )
    return {
        name: {
            language: mapping[name] for language, mapping in labels.items() if name in mapping
        }
        for name in sorted(visible)
    }


def starter(work):
    return {
        p.name: p.read_text(encoding="utf8")
        for p in (assignment(work) / "starter").iterdir()
        if p.is_file()
    }


def cases(work, hidden):
    for visibility in ["public", "hidden"] if hidden else ["public"]:
        rows = json.loads(
            (assignment(work) / ("tests_" + visibility) / "cases.json").read_text(
                encoding="utf8"
            )
        )
        yield from ((visibility, row) for row in rows)
