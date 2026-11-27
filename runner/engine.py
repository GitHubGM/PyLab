"""Restricted Docker client. No arbitrary image, entry point, mount or option is accepted."""

import base64
import json
import re
import subprocess
import threading
import time
import uuid

IMAGE = "pylab-sandbox:local"
VOLUME = re.compile(r"pylab-env-[0-9a-f]{32}\Z")
FILE = re.compile(r"[A-Za-z][A-Za-z0-9_]{0,44}\.(?:py|csv|json|txt)\Z")
LIMIT = 32768
SLOTS = threading.BoundedSemaphore(4)


def encode(data):
    return base64.b64encode(json.dumps(data, ensure_ascii=False).encode()).decode()


def volume_name(value):
    if not isinstance(value, str) or not VOLUME.fullmatch(value):
        raise ValueError("invalid environment")
    return value


def validate(payload):
    files = payload["files"]
    if not isinstance(files, dict) or "main.py" not in files or len(files) > 16:
        raise ValueError("invalid workspace")
    if any(not FILE.fullmatch(k) or not isinstance(v, str) for k, v in files.items()):
        raise ValueError("invalid workspace file")
    if payload.get("function") is not None and not re.fullmatch(
        r"[a-z][a-z0-9_]{0,50}", payload["function"]
    ):
        raise ValueError("invalid function")
    if len(encode(payload)) > 110000:
        raise ValueError("workspace too large")


def options(name, install=False):
    memory = "1600m" if install else "384m"
    return [
        "--name",
        name,
        "--label",
        "pylab.disposable=1",
        "--user",
        "65534:65534",
        "--network",
        "pylab-packages" if install else "none",
        "--read-only",
        "--tmpfs",
        "/tmp:rw,nosuid,nodev,size=" + ("1024m" if install else "32m"),
        "--cap-drop",
        "ALL",
        "--security-opt",
        "no-new-privileges",
        "--cpus",
        "1",
        "--memory",
        memory,
        "--memory-swap",
        memory,
        "--pids-limit",
        "32",
        "--ulimit",
        "nofile=128:128",
        "--log-driver",
        "none",
    ]


def docker(*args, timeout=30):
    return subprocess.run(
        ["docker", *args], capture_output=True, timeout=timeout, check=True
    )


def execute(command, mounts, seconds, install=False):
    name = "pylab-job-" + uuid.uuid4().hex
    buffers = [bytearray(), bytearray()]
    overflow = threading.Event()

    def drain(stream, buf):
        while chunk := stream.read1(4096):
            room = LIMIT - len(buf)
            buf.extend(chunk[:room])
            if len(chunk) > room:
                overflow.set()
                return

    with SLOTS:
        expires = str(int(time.time()) + seconds + 90)
        args = [
            "create",
            *options(name, install),
            "--label",
            "pylab.expires=" + expires,
            "--ipc",
            "none",
            *mounts,
            IMAGE,
            *command,
        ]
        docker(*args)
        proc = subprocess.Popen(
            ["docker", "start", "--attach", name],
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
        )
        readers = [
            threading.Thread(target=drain, args=(s, b), daemon=True)
            for s, b in zip((proc.stdout, proc.stderr), buffers)
        ]
        for reader in readers:
            reader.start()
        until = time.monotonic() + seconds
        status = None
        try:
            while proc.poll() is None:
                if overflow.wait(0.03) or time.monotonic() >= until:
                    status = "output_limit" if overflow.is_set() else "timeout"
                    break
            if status is None:
                state = json.loads(
                    docker("inspect", "-f", "{{json .State}}", name).stdout
                )
                status = (
                    "memory_limit"
                    if state["OOMKilled"]
                    else {
                        0: "ok",
                        41: "syntax_error",
                        42: "missing_library",
                        43: "memory_limit",
                        125: "runtime_error",
                    }.get(state["ExitCode"], "runtime_error")
                )
                if state["Error"] or state["Status"] != "exited":
                    status = "internal_error"
        finally:
            try:
                docker("rm", "-f", name)
            finally:
                if proc.poll() is None:
                    proc.kill()
                proc.wait()
                for reader in readers:
                    reader.join(2)
                proc.stdout.close()
                proc.stderr.close()
        out, err = (b.decode("utf8", errors="replace") for b in buffers)
        return {
            "status": "output_limit" if overflow.is_set() else status,
            "out": out,
            "err": err,
        }


def run(body):
    payload = body["payload"]
    validate(payload)
    mounts = []
    if body.get("environment"):
        volume = volume_name(body["environment"])
        docker("volume", "inspect", volume)
        mounts = ["-v", volume + ":/packages:ro"]
    return execute(
        ["python", "-IB", "/opt/bootstrap.py", encode(payload)],
        mounts,
        max(1, min(int(body.get("seconds", 5)), 15)),
    )
