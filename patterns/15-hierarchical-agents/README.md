# 15. Hierarchical Agents

Organize agents into manager, lead, and worker layers for large tasks.

## Use When

- Tasks require decomposition at several levels.
- Different scopes need different context windows.

## Minimal Architecture

```mermaid
flowchart LR
    User[User or Event] --> Agent[Hierarchical Agents]
    Agent --> State[(State)]
    Agent --> Tools[Tools or Models]
    Agent --> Output[Result]
```

## Implementation Notes

- Push decisions to the lowest competent layer.
- Use compact status reports between layers.

## Production Checks

- Detect bottlenecks at manager nodes.
- Track accountability for each artifact.

## Run The Demo

```powershell
agentic-pattern 15-hierarchical-agents
python patterns/15-hierarchical-agents/demo.py
```

## Extend It

- Swap `MockLLM` for a real model client.
- Add pattern-specific evaluations in `evaluation/`.
- Add tracing fields from `observability/trace-schema.json`.
