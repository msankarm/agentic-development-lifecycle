from __future__ import annotations

from typing import TypedDict, Literal, Any, Dict

Phase = Literal["Intent", "Implementation", "Evaluation", "Monitoring"]

class FrameworkState(TypedDict, total=False):
    current_phase: Phase
    intent: str
    specs: str
    tests: str
    metrics: Dict[str, Any]
    messages: list

def route(state: FrameworkState) -> str:
    """Simple deterministic router used by the supervisor.

    In production you'd likely use:
    - policy rules
    - phase gates
    - evaluation signals
    - safety constraints
    """
    phase = state.get("current_phase", "Intent")
    if phase == "Intent":
        return "researcher"
    if phase == "Implementation":
        return "coder"
    if phase == "Evaluation":
        return "qa"
    return "monitor"
