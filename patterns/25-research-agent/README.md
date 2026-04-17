# 25. Research Agent

Search, read, extract claims, synthesize findings, and preserve source provenance.

## Use When

- Questions need external evidence.
- The answer should be sourced.

## Minimal Architecture

```mermaid
flowchart LR
    User[User or Event] --> Agent[Research Agent]
    Agent --> State[(State)]
    Agent --> Tools[Tools or Models]
    Agent --> Output[Result]
```

## Implementation Notes

- Separate search, reading, note-taking, and synthesis.
- Track source reliability.

## Production Checks

- Detect source conflicts.
- Cite claims back to evidence.

## Run The Demo

```powershell
agentic-pattern 25-research-agent
python patterns/25-research-agent/demo.py
```

## Extend It

- Swap `MockLLM` for a real model client.
- Add pattern-specific evaluations in `evaluation/`.
- Add tracing fields from `observability/trace-schema.json`.
