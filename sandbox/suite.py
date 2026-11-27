"""Run learner pytest code only inside a sandbox, or trusted instructor fixtures in validation."""

import contextlib
import os
import sys
from types import ModuleType


def run_suite(observations):
    import pytest

    observed = {n: value for n, value in observations}
    adapter = ModuleType("billing")

    def invoice(units):
        if type(units) is not int or units not in observed:
            raise ValueError(
                "Declare the integer input in test_vectors() before testing it"
            )
        return observed[units]

    adapter.invoice = invoice
    previous = sys.modules.get("billing")
    sys.modules["billing"] = adapter
    sys.modules.pop("test_billing", None)
    sys.modules.pop("main", None)
    report = {"run": 0, "failed": 0, "errors": 0}

    class Outcomes:
        def pytest_runtest_makereport(self, item, call):
            if call.when == "call":
                report["run"] += 1
                if call.excinfo is not None:
                    field = (
                        "failed"
                        if call.excinfo.errisinstance(AssertionError)
                        else "errors"
                    )
                    report[field] += 1
            elif call.excinfo is not None:
                report["errors"] += 1

    try:
        os.environ["PYTEST_DISABLE_PLUGIN_AUTOLOAD"] = "1"
        result = pytest.main(
            [
                "-qq",
                "--tb=no",
                "--disable-warnings",
                "-p",
                "no:cacheprovider",
                "test_billing.py",
            ],
            plugins=[Outcomes()],
        )
        report["exit"] = int(result)
        return report
    finally:
        sys.modules.pop("test_billing", None)
        sys.modules.pop("main", None)
        if previous is None:
            sys.modules.pop("billing", None)
        else:
            sys.modules["billing"] = previous
