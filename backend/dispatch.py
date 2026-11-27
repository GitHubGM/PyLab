"""Transfer committed jobs to RQ. Reconcile interrupted transfers with durable DB rows."""

import logging
import os
import time
from redis import Redis
from rq import Queue
from rq.serializers import JSONSerializer
from sqlalchemy import select
from .models import DB, Job

queue = Queue(
    "pylab",
    connection=Redis.from_url(os.environ["REDIS_URL"]),
    serializer=JSONSerializer,
)


def tick():
    with DB.begin() as db:
        jobs = db.scalars(
            select(Job)
            .where(Job.status.in_(["queued", "dispatched"]))
            .order_by(Job.id)
            .with_for_update(skip_locked=True)
        ).all()
        users = set()
        for j in jobs:
            if j.user_id in users:
                continue
            users.add(j.user_id)
            key = f"pylab-{j.id}"
            task = queue.fetch_job(key)
            if task is None:
                queue.enqueue(
                    "backend.jobs.perform",
                    j.id,
                    job_id=key,
                    job_timeout=900,
                    result_ttl=86400,
                )
                j.status = "dispatched"
            elif task.get_status() in {"failed", "stopped", "canceled", "finished"}:
                j.status = "internal_error"
                j.result = {"status": "internal_error"}


if __name__ == "__main__":
    while True:
        try:
            tick()
        except Exception:
            logging.exception("Queue dispatch unavailable")
        time.sleep(1)
