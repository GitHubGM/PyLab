"""Install only in /tmp. Publish regular wheel contents after pip exits."""

import base64
import json
import re
from importlib.metadata import distributions
import os
from pathlib import Path
import shutil
import subprocess
import sys

pins = json.loads(base64.b64decode(sys.argv[1]))
stage = Path("/tmp/site")
cmd = [
    sys.executable,
    "-Im",
    "pip",
    "--isolated",
    "install",
    "--disable-pip-version-check",
    "--no-cache-dir",
    "--no-compile",
    "--no-warn-script-location",
    "--only-binary=:all:",
    "--index-url",
    "http://proxy:8080/simple/",
    "--trusted-host",
    "proxy",
    "--target",
    str(stage),
    *[f"{k}=={v}" for k, v in sorted(pins.items())],
]
subprocess.run(cmd, check=True)
files = list(stage.rglob("*"))
if any(p.is_symlink() or not (p.is_file() or p.is_dir()) for p in files):
    sys.exit("Unsupported wheel contents")
if (
    sum(p.stat().st_size for p in files if p.is_file()) > 512 * 1024**2
    or len(files) > 50000
):
    sys.exit("Environment exceeds storage quota")
shutil.copytree(stage, "/publish/site")
manifest = {
    re.sub(r"[-_.]+", "-", dist.metadata["Name"].lower()): dist.version
    for dist in distributions(path=[str(stage)])
}
print("PYLAB_PACKAGES=" + json.dumps(manifest, sort_keys=True))
