# 34. Agent Marketplace

Expose agents and tools through discoverable capability manifests and trust policies.

## Use When

- Teams need reusable agents.
- Capabilities should be selected dynamically.

## Minimal Architecture

```mermaid
flowchart LR
    User[User or Event] --> Agent[Agent Marketplace]
    Agent --> State[(State)]
    Agent --> Tools[Tools or Models]
    Agent --> Output[Result]
```

## Implementation Notes

- Publish capability cards.
- Include auth, cost, and risk metadata.

## Production Checks

- Review marketplace submissions.
- Monitor usage and abuse.

## Run The Demo

```powershell
agentic-pattern 34-agent-marketplace
python patterns/34-agent-marketplace/demo.py
```

## Extend It

- Swap `MockLLM` for a real model client.
- Add pattern-specific evaluations in `evaluation/`.
- Add tracing fields from `observability/trace-schema.json`.
