# 13. Multi Agent

Coordinate several specialized agents to solve a task collaboratively.

## Use When

- Specialized roles are useful.
- Work can be split without losing coherence.

## Minimal Architecture

```mermaid
flowchart LR
    User[User or Event] --> Agent[Multi Agent]
    Agent --> State[(State)]
    Agent --> Tools[Tools or Models]
    Agent --> Output[Result]
```

## Implementation Notes

- Define agent contracts.
- Use a shared task state.

## Production Checks

- Measure coordination overhead.
- Prevent unbounded agent chatter.

## Run The Demo

```powershell
agentic-pattern 13-multi-agent
python patterns/13-multi-agent/demo.py
```

## Extend It

- Swap `MockLLM` for a real model client.
- Add pattern-specific evaluations in `evaluation/`.
- Add tracing fields from `observability/trace-schema.json`.
