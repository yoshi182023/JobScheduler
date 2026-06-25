

from dataclasses import dataclass

@dataclass
class Job:
    job_id: str
    priority: int  # higher is more urgent
    sla_deadline_ts: int  # unix timestamp (seconds)
    estimated_duration_s: int
    
  