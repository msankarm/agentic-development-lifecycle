from __future__ import annotations
from typing import Dict, Any

def result(payload: Dict[str, Any], summary: str) -> Dict[str, Any]:
    return {"summary": summary, "payload": payload}
