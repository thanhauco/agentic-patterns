# 26. Deep Research

Run long-horizon research with decomposition, iterative search, verification, and synthesis.

## Use When

- The topic is broad or ambiguous.
- A shallow search is insufficient.

## Minimal Architecture

```mermaid
flowchart LR
    User[User or Event] --> Agent[Deep Research]
    Agent --> State[(State)]
    Agent --> Tools[Tools or Models]
    Agent --> Output[Result]
```

## Implementation Notes

- Maintain a research plan and evidence table.
- Revisit queries as knowledge improves.

## Production Checks

- Checkpoint progress.
- Expose uncertainty and unresolved questions.

## Run The Demo

```powershell
agentic-pattern 26-deep-research
python patterns/26-deep-research/demo.py
```

## Extend It

- Swap `MockLLM` for a real model client.
- Add pattern-specific evaluations in `evaluation/`.
- Add tracing fields from `observability/trace-schema.json`.
