"""Reap expired KodDapter containers after an interrupted runner request or restart."""

import logging
import re
import threading
import time
from engine import docker


def reap():
    while True:
        try:
            output = docker(
                "ps",
                "-a",
                "--filter",
                "label=pylab.disposable=1",
                "--format",
                '{{.Names}} {{.Label "pylab.expires"}}',
            ).stdout.decode()
            for line in output.splitlines():
                match = re.fullmatch(r"(pylab-job-[a-f0-9]{32}) ([0-9]+)", line)
                if match and int(match[2]) < time.time():
                    docker("rm", "-f", match[1])
        except Exception:
            logging.exception("Could not reconcile expired sandbox containers")
        time.sleep(30)


def start():
    threading.Thread(target=reap, name="expired-containers", daemon=True).start()
