import json
import re
from functools import lru_cache
from pathlib import Path
import yaml

COURSE = Path(__file__).resolve().parents[1] / "course"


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
