# 11. RAG

Retrieve relevant context from documents before generating an answer.

## Use When

- Knowledge changes often.
- Answers must cite or ground in sources.

## Minimal Architecture

```mermaid
flowchart LR
    User[User or Event] --> Agent[RAG]
    Agent --> State[(State)]
    Agent --> Tools[Tools or Models]
    Agent --> Output[Result]
```

## Implementation Notes

- Chunk for meaning, not only token count.
- Rerank before generation when quality matters.

## Production Checks

- Evaluate retrieval and answer quality separately.
- Track source coverage.

## Run The Demo

```powershell
agentic-pattern 11-rag
python patterns/11-rag/demo.py
```

## Extend It

- Swap `MockLLM` for a real model client.
- Add pattern-specific evaluations in `evaluation/`.
- Add tracing fields from `observability/trace-schema.json`.
