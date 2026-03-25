# 19. Tree of Thoughts

Search a tree of intermediate reasoning states and select promising branches.

## Use When

- Greedy reasoning gets stuck.
- Intermediate states can be scored.

## Minimal Architecture

```mermaid
flowchart LR
    User[User or Event] --> Agent[Tree of Thoughts]
    Agent --> State[(State)]
    Agent --> Tools[Tools or Models]
    Agent --> Output[Result]
```

## Implementation Notes

- Generate branches at decision points.
- Prune low-value branches early.

## Production Checks

- Track branching factor and cost.
- Use deterministic validators when available.

## Run The Demo

```powershell
agentic-pattern 19-tree-of-thoughts
python patterns/19-tree-of-thoughts/demo.py
```

## Extend It

- Swap `MockLLM` for a real model client.
- Add pattern-specific evaluations in `evaluation/`.
- Add tracing fields from `observability/trace-schema.json`.
