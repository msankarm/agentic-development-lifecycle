from __future__ import annotations

import os
import json
from typing import TypedDict, List, Annotated
from langgraph.graph import StateGraph, START, END
from langgraph.graph.message import add_messages

from src.core.factory import LLMFactory
from src.core.supervisor import route, FrameworkState
from src.agents import researcher, coder, qa, monitor


class GraphState(TypedDict, total=False):
    messages: Annotated[List, add_messages]
    current_phase: str
    intent: str
    specs: str
    tests: str
    metrics: dict


def supervisor_node(state: GraphState):
    agent = route(state)  # deterministic routing for demo
    return {"messages": [{"role": "system", "content": f"Supervisor routed to: {agent}"}], "selected_agent": agent}

def worker_node(state: GraphState):
    agent = state.get("selected_agent", "researcher")
    if agent == "researcher":
        out = researcher.run(state.get("intent", "Define system intent"))
        state["current_phase"] = "Implementation"
        state["specs"] = "Implement ADLC scaffold"
    elif agent == "coder":
        out = coder.run(state.get("specs", "Implement scaffold"))
        state["current_phase"] = "Evaluation"
        state["tests"] = "Run unit tests"
    elif agent == "qa":
        out = qa.run(state.get("tests", "Run tests"))
        state["current_phase"] = "Monitoring"
        state["metrics"] = {"latency_ms": 120, "error_rate": 0.0}
    else:
        out = monitor.run(state.get("metrics", {}))
        state["current_phase"] = "Monitoring"
    return {"messages": [{"role": "assistant", "content": json.dumps(out)}]}

builder = StateGraph(GraphState)
builder.add_node("supervisor", supervisor_node)
builder.add_node("worker", worker_node)
builder.add_edge(START, "supervisor")
builder.add_edge("supervisor", "worker")
builder.add_edge("worker", END)

app = builder.compile()

def main():
    initial = {"messages": [{"role": "user", "content": "Start ADLC demo"}], "current_phase": "Intent", "intent": "Build ADLC demo"}
    result = app.invoke(initial)
    print(result["messages"][-1]["content"])

if __name__ == "__main__":
    main()
