import re
import json
import uuid
from engine import docker, encode, execute


def valid_pin(name, version):
    return (
        isinstance(name, str)
        and isinstance(version, str)
        and bool(
            re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", name)
            and len(name) <= 60
            and re.fullmatch(
                r"(?:0|[1-9][0-9]{0,5})(?:\.(?:0|[1-9][0-9]{0,5})){1,3}", version
            )
        )
    )


def install(body):
    pins = body["packages"]
    if (
        not isinstance(pins, dict)
        or len(pins) > 24
        or any(not valid_pin(k, v) for k, v in pins.items())
    ):
        raise ValueError("invalid package set")
    if not pins:
        return {
            "status": "ok",
            "out": "",
            "err": "",
            "environment": None,
            "resolved": {},
        }
    name = "pylab-env-" + uuid.uuid4().hex
    docker("volume", "create", "--label", "pylab.environment=1", name)
    keep = False
    try:
        result = execute(
            ["python", "-IB", "/opt/install.py", encode(pins)],
            ["-v", name + ":/publish"],
            240,
            install=True,
        )
        if result["status"] == "ok":
            log, marker, manifest = result["out"].rpartition("PYLAB_PACKAGES=")
            if not marker:
                raise RuntimeError("Missing installer manifest")
            result["resolved"] = json.loads(manifest)
            result["out"] = log
            result["environment"] = name
            keep = True
        return result
    finally:
        if not keep:
            docker("volume", "rm", name)
