

from scheduler.models import Job


def select_jobs(jobs: list[Job], capacity: int, current_ts: int) -> list[Job]:
    """
    Select up to `capacity` jobs to dispatch in this cycle.
    Rules:
    1. Exclude jobs whose sla_deadline_ts is already past (< current_ts).
    2. Among eligible jobs, pick up to `capacity` jobs by highest priority first.
    3. Break ties on priority by earliest sla_deadline_ts.
    4. Return selected jobs in dispatch order (highest priority first).
    """
    # TODO: Select and return up to`capacity` jobs, filtering expired ones and
    #  ranking by priority then earliest deadtline.
        # 1. filter out expired jobs
    eligible_jobs = [
        job for job in jobs
        if job.sla_deadline_ts >= current_ts
    ]

    # 2. sort by priority (desc), then deadline (asc)
    eligible_jobs.sort(
        key=lambda job: (
            -job.priority,
            job.sla_deadline_ts
        )
    )

       # 3. take top-k
    return eligible_jobs[:capacity]
