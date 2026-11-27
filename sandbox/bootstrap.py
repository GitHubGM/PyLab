"""Inside the disposable sandbox only. Its entire response is untrusted."""

import base64
import contextlib
import importlib
import io
import json
import os
from pathlib import Path
import runpy
import sys
import traceback

sys.path.insert(0, "/opt")
from suite import run_suite


def main():
    payload = json.loads(base64.b64decode(sys.argv[1]))
    work = Path("/tmp/work")
    work.mkdir()
    os.chdir(work)
    for filename, content in payload["files"].items():
        Path(filename).write_text(content, encoding="utf8")
    sys.path[:0] = [str(work), "/packages/site"]
    sys.stdin = io.StringIO(payload.get("stdin", ""))
    if "observations" in payload:
        with contextlib.redirect_stdout(sys.stderr):
            result = run_suite(payload["observations"])
        print(json.dumps(result))
        return
    if payload.get("function") is None:
        runpy.run_path("main.py", run_name="__main__")
        return
    with contextlib.redirect_stdout(sys.stderr):
        value = getattr(importlib.import_module("main"), payload["function"])(
            *payload["args"]
        )
    print(json.dumps(value, allow_nan=False))


if __name__ == "__main__":
    try:
        main()
    except (SyntaxError, ModuleNotFoundError, MemoryError) as exc:
        traceback.print_exc()
        sys.exit(
            41
            if isinstance(exc, SyntaxError)
            else 42 if isinstance(exc, ModuleNotFoundError) else 43
        )
