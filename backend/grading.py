"""Trusted comparison. The sandbox can propose a JSON value, never a score."""

import json
import math
import re
from .catalog import cases


def equivalent(actual, expected):
    if type(expected) in (int, float) and type(actual) in (int, float):
        return math.isclose(actual, expected, rel_tol=1e-8, abs_tol=1e-8)
    if type(actual) is not type(expected):
        return False
    if isinstance(expected, list):
        return len(actual) == len(expected) and all(
            equivalent(x, y) for x, y in zip(actual, expected)
        )
    if isinstance(expected, dict):
        return actual.keys() == expected.keys() and all(
            equivalent(actual[k], v) for k, v in expected.items()
        )
    return actual == expected


def billing_observation(n, variant):
    value = 0 if n == 0 else 5 + min(10, n) * 2 + max(0, n - 10)
    return {
        "correct": value,
        "empty_fee": 5 if n == 0 else value,
        "flat_rate": 0 if n == 0 else 5 + n * 2,
        "capped_total": min(45, value),
        "early_discount": 0 if n == 0 else 5 + min(9, n) * 2 + max(0, n - 9),
        "missing_fee": 0 if n == 0 else value - 5,
    }[variant]


def mutation(vectors, variant):
    """Independently verify the submitted assertions before considering pytest outcomes."""
    if not isinstance(vectors, list) or not 1 <= len(vectors) <= 60:
        return False
    for pair in vectors:
        if (
            not isinstance(pair, list)
            or len(pair) != 2
            or any(type(x) is not int for x in pair)
        ):
            return False
        n, expected = pair
        if not 0 <= n <= 50 or billing_observation(n, "correct") != expected:
            return False
    passed = all(billing_observation(n, variant) == expected for n, expected in vectors)
    return passed if variant == "correct" else not passed


def compare(reply, case):
    status = reply["status"]
    if status != "ok":
        return False, status, reply.get("err", "")[-1600:] or status
    try:
        actual = json.loads(reply["out"])
        passed = (
            mutation(actual, case["variant"])
            if "variant" in case
            else equivalent(actual, case["expected"])
        )
    except (ValueError, TypeError, OverflowError, RecursionError):
        return False, "wrong_answer", {"message": "json_result_required"}
    detail = (
        ""
        if passed
        else (
            {"message": "mutation_failed"}
            if "variant" in case
            else {
                "input": repr(case["args"])[:500],
                "expected": repr(case["expected"])[:500],
                "received": repr(actual)[:600],
            }
        )
    )
    return passed, "ok" if passed else "wrong_answer", detail


def suite_outcome(report, variant):
    if not isinstance(report, dict) or any(
        type(report.get(k)) is not int for k in ("run", "failed", "errors", "exit")
    ):
        return False
    if report["run"] <= 0 or report["errors"] != 0:
        return False
    if variant == "correct":
        return report["exit"] == 0 and report["failed"] == 0
    return report["exit"] == 1 and 0 < report["failed"] <= report["run"]


def grade(work, hidden, invoke, penalty=0, run_suite=None):
    rows = []
    earned = total = 0
    reports = {}
    failure_status = "ok"
    missing_module = None
    for visibility, case in cases(work, hidden):
        reply = invoke(case["function"], case["args"])
        passed, status, detail = compare(reply, case)
        if passed and "variant" in case:
            vectors = json.loads(reply["out"])
            for variant in dict.fromkeys(["correct", case["variant"]]):
                observations = [
                    (n, billing_observation(n, variant)) for n, _ in vectors
                ]
                key = (tuple(observations), variant == "correct")
                if key not in reports:
                    reports[key] = run_suite(observations)
                response = reports[key]
                if response["status"] != "ok":
                    passed, status, detail = (
                        False,
                        response["status"],
                        response.get("err", "")[-1600:],
                    )
                else:
                    try:
                        passed = suite_outcome(json.loads(response["out"]), variant)
                    except (ValueError, TypeError, RecursionError):
                        passed = False
                    if not passed:
                        status, detail = "wrong_answer", {"message": "mutation_failed"}
                if not passed:
                    break
        if status == "internal_error":
            return {"status": status}, None
        if not passed and failure_status in {"ok", "wrong_answer"}:
            failure_status = status
        if status == "missing_library" and isinstance(detail, str):
            match = re.search(
                r"No module named ['\"]([A-Za-z0-9_.-]{1,100})['\"]", detail
            )
            if match:
                missing_module = match[1]
        row = {
            "visibility": visibility,
            "category": case["category"],
            "passed": passed,
            "status": (
                status if visibility == "public" else ("passed" if passed else "failed")
            ),
        }
        if visibility == "public":
            row.update(name=case["name"], detail=detail)
        rows.append(row)
        total += case["weight"]
        earned += case["weight"] * passed
    maximum = 20 if work.endswith("lab") else 10
    score = round(maximum * earned / total * (1 - penalty / 100), 2)
    result = {"status": failure_status, "tests": rows}
    if missing_module:
        result["module"] = missing_module
    return result, score
