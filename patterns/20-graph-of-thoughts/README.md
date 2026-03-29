# 20. Graph of Thoughts

Represent reasoning as reusable graph nodes that can merge, revise, or depend on each other.

## Use When

- Reasoning paths share subproblems.
- You need non-linear workflows.

## Minimal Architecture

```mermaid
flowchart LR
    User[User or Event] --> Agent[Graph of Thoughts]
    Agent --> State[(State)]
    Agent --> Tools[Tools or Models]
    Agent --> Output[Result]
```

## Implementation Notes

- Make nodes typed.
- Cache reusable node outputs.

## Production Checks

- Detect cycles.
- Record dependency provenance.

## Run The Demo

```powershell
agentic-pattern 20-graph-of-thoughts
python patterns/20-graph-of-thoughts/demo.py
```

## Extend It

- Swap `MockLLM` for a real model client.
- Add pattern-specific evaluations in `evaluation/`.
- Add tracing fields from `observability/trace-schema.json`.
