"""Minimal worker scaffold.

In production, replace with Celery/RQ/BullMQ worker consuming durable queue.
"""

import time


def run_job(job_type: str, payload: dict) -> dict:
    time.sleep(0.1)
    return {
        "job_type": job_type,
        "status": "completed",
        "payload": payload,
    }


if __name__ == "__main__":
    sample = run_job("ingestion", {"project_id": "demo"})
    print(sample)
