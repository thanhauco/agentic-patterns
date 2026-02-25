# 12. GraphRAG

Retrieve over entities, relationships, and communities instead of only text chunks.

## Use When

- Questions depend on relationships.
- A corpus has entities worth modeling.

## Minimal Architecture

```mermaid
flowchart LR
    User[User or Event] --> Agent[GraphRAG]
    Agent --> State[(State)]
    Agent --> Tools[Tools or Models]
    Agent --> Output[Result]
```

## Implementation Notes

- Extract entities and edges.
- Combine graph neighborhoods with text evidence.

## Production Checks

- Version graph extraction prompts.
- Monitor stale relationships.

## Run The Demo

```powershell
agentic-pattern 12-graphrag
python patterns/12-graphrag/demo.py
```

## Extend It

- Swap `MockLLM` for a real model client.
- Add pattern-specific evaluations in `evaluation/`.
- Add tracing fields from `observability/trace-schema.json`.
