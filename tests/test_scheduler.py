from scheduler.models import Job
from scheduler.scheduler import select_jobs


def test_select_jobs_respects_priority_and_deadline():
    current_ts = 1000
    jobs = [
        Job(job_id="a", priority=1, sla_deadline_ts=current_ts + 300, estimated_duration_s=10),
        Job(job_id="b", priority=10, sla_deadline_ts=current_ts + 3600, estimated_duration_s=5),
        Job(job_id="c", priority=5, sla_deadline_ts=current_ts + 30, estimated_duration_s=8),
        Job(job_id="d", priority=5, sla_deadline_ts=current_ts + 60, estimated_duration_s=3),
    ]

    selected = select_jobs(jobs, capacity=2, current_ts=current_ts)
    ids = [j.job_id for j in selected]
    assert ids == ["b", "c"]


def test_select_jobs_excludes_expired():
    current_ts = 1000
    jobs = [
        Job(job_id="x", priority=2, sla_deadline_ts=current_ts - 1, estimated_duration_s=5),
        Job(job_id="y", priority=1, sla_deadline_ts=current_ts + 10, estimated_duration_s=2),
    ]
    selected = select_jobs(jobs, capacity=2, current_ts=current_ts)
    ids = [j.job_id for j in selected]
    assert "x" not in ids
    assert "y" in ids
