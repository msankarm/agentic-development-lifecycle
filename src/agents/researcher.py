from __future__ import annotations
from ._common import result

def run(intent: str) -> dict:
    # Production: integrate retrieval, policy, constraints, trace IDs, etc.
    return result(
        {"intent": intent, "requirements": ["functional", "non-functional"], "constraints": ["security", "latency"]},
        "Research completed: requirements + constraints drafted."
    )
