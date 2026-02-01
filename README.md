# Agentic Development Lifecycle (ADLC)

**Author:** Sankara Narayanan  
*AI Architect | Expert in Agentic AI & GenAI | Cloud-Native Platforms*

---

## Overview

The **Agentic Development Lifecycle (ADLC)** is a production-first framework for building **stateful, autonomous, multi-agent systems**
that operate across the full **software development lifecycle (SDLC)**.

ADLC systems are designed to:
- Separate **reasoning**, **tooling**, and **execution**
- Maintain explicit, observable **lifecycle state**
- Run continuously in production (proactive, not reactive)
- Support a **Supervisor–Worker** multi-agent pattern to prevent context bloat

---

## Architecture

ADLC integrates three critical layers:

- 🧠 **The Brain (LangGraph)** — explicit state + deterministic orchestration  
- ✋ **The Hands (MCP)** — standardized tool/data connectivity ("USB‑C for tools")  
- ⚙️ **The Execution (OpenClaw)** — persistent runtime for background tasks + monitoring

See `assets/images/` for generated architecture diagrams.

---

## Quickstart (Docker)

1) Copy environment variables:

```bash
cp .env.example .env
```

2) Build and start services:

```bash
docker-compose up --build
```

3) Run a smoke test:

```bash
python scripts/smoke_test.py
```

---

## Repository Structure

```
.
├── assets/images/         # Generated diagrams with watermark
├── src/
│   ├── agents/            # Worker agents (researcher/coder/qa/monitor)
│   ├── core/              # LLM factory + supervisor routing
│   ├── tools/             # MCP tool server
│   ├── openclaw/          # Execution runtime adapter + heartbeat sample
│   └── main.py            # LangGraph entrypoint
├── scripts/               # Utility scripts
├── tests/                 # Unit tests
├── docker-compose.yml
├── .env.example
└── README.md
```

---

## Design Notes

### Supervisor–Worker Pattern
A **Supervisor Agent** routes tasks to specialized worker agents:
- **Researcher** (intent discovery, requirements, constraints)
- **Coder** (implementation, patch generation, refactors)
- **QA** (tests, validation, guardrails)
- **Monitor** (prod telemetry, alerts, self-healing triggers)

### Production Readiness Principles
- Explicit state transitions (replayable, debuggable)
- Tool boundary isolation (auditable + secure)
- Structured logging + observability hooks
- Minimal context per agent (cost + reliability)

---

## License
MIT
