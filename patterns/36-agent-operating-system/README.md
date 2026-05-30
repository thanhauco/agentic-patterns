# 36. Agent Operating System

Provide shared runtime services for agents: identity, memory, tools, scheduling, policy, and observability.

## Use When

- Many agents must run together.
- Platform capabilities should be reused.

## Minimal Architecture

```mermaid
flowchart LR
    User[User or Event] --> Agent[Agent Operating System]
    Agent --> State[(State)]
    Agent --> Tools[Tools or Models]
    Agent --> Output[Result]
```

## Implementation Notes

- Define runtime APIs.
- Separate tenant, user, and agent identity.

## Production Checks

- Enforce policy centrally.
- Make runs inspectable and replayable.

## Run The Demo

```powershell
agentic-pattern 36-agent-operating-system
python patterns/36-agent-operating-system/demo.py
```

## Extend It

- Swap `MockLLM` for a real model client.
- Add pattern-specific evaluations in `evaluation/`.
- Add tracing fields from `observability/trace-schema.json`.
