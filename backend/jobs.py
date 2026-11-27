import json
import os
from urllib.request import Request, urlopen
from sqlalchemy import select, text
from .models import DB, Draft, Job, Package
from .grading import grade
from .catalog import weeks


def runner(route, body, timeout=60):
    request = Request(
        os.environ["RUNNER_URL"] + "/" + route,
        data=json.dumps(body).encode(),
        headers={
            "Content-Type": "application/json",
            "Authorization": "Bearer " + os.environ["RUNNER_TOKEN"],
        },
    )
    with urlopen(request, timeout=timeout) as response:
        return json.load(response)


def perform(jid):
    with DB.begin() as db:
        job = db.get(Job, jid)
        if not job:
            return
        # A database session lock disappears automatically on worker/connection failure.
        db.execute(text("SELECT pg_advisory_xact_lock(:uid)"), {"uid": job.user_id})
        db.refresh(job, with_for_update=True)
        if job.status in {"done", "internal_error"}:
            return
        try:
            if job.action in {"install", "uninstall"}:
                draft = db.get(Draft, (job.user_id, job.work))
                pins = dict(draft.packages)
                name = job.parameters["name"]
                if job.action == "install":
                    pins[name] = job.parameters["version"]
                else:
                    pins.pop(name, None)
                for key, version in pins.items():
                    allowed = db.get(Package, key)
                    if not allowed or allowed.version != version:
                        job.result = {"status": "not_allowed"}
                        job.status = "done"
                        return
                result = runner("install", {"packages": pins}, 300)
                if result["status"] == "ok":
                    draft.packages = pins
                    draft.resolved = result.pop("resolved")
                    draft.environment = result.pop("environment")
                job.result = result
            else:

                def invoke(function=None, args=None):
                    return runner(
                        "run",
                        {
                            "environment": job.environment,
                            "seconds": weeks()[int(job.work[:2])][1]["time_limit"],
                            "payload": {
                                "files": job.snapshot,
                                "function": function,
                                "args": args or [],
                                "stdin": job.parameters.get("stdin", ""),
                            },
                        },
                    )

                if job.action in {"submit", "check"}:

                    def run_suite(observations):
                        return runner(
                            "run",
                            {
                                "environment": job.environment,
                                "seconds": 12,
                                "payload": {
                                    "files": job.snapshot,
                                    "observations": observations,
                                },
                            },
                        )

                    result, score = grade(
                        job.work, job.action == "submit", invoke, job.penalty, run_suite
                    )
                    job.result = result
                    if job.action == "submit":
                        job.score = score
                else:
                    job.result = invoke()
            job.status = (
                "internal_error"
                if job.result.get("status") == "internal_error"
                else "done"
            )
        except Exception:
            import logging

            logging.exception("Operation %s failed", jid)
            job.status = "internal_error"
            job.result = {"status": "internal_error"}
