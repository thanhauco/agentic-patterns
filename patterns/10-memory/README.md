# 10. Memory

Persist useful facts, episodes, and preferences across turns or sessions.

## Use When

- User or task context matters over time.
- Recall improves outcomes.

## Minimal Architecture

```mermaid
flowchart LR
    User[User or Event] --> Agent[Memory]
    Agent --> State[(State)]
    Agent --> Tools[Tools or Models]
    Agent --> Output[Result]
```

## Implementation Notes

- Separate working, episodic, semantic, and preference memory.
- Write memories deliberately.

## Production Checks

- Support deletion and correction.
- Evaluate retrieval precision.

## Run The Demo

```powershell
agentic-pattern 10-memory
python patterns/10-memory/demo.py
```

## Extend It

- Swap `MockLLM` for a real model client.
- Add pattern-specific evaluations in `evaluation/`.
- Add tracing fields from `observability/trace-schema.json`.
