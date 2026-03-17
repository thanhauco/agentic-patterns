# 17. Voting

Collect decisions from multiple agents, prompts, or models and choose by voting or scoring.

## Use When

- Independent judgments reduce variance.
- Final selection can be automated.

## Minimal Architecture

```mermaid
flowchart LR
    User[User or Event] --> Agent[Voting]
    Agent --> State[(State)]
    Agent --> Tools[Tools or Models]
    Agent --> Output[Result]
```

## Implementation Notes

- Normalize candidates before voting.
- Use tie-breakers.

## Production Checks

- Watch correlated failures.
- Log dissenting votes for audits.

## Run The Demo

```powershell
agentic-pattern 17-voting
python patterns/17-voting/demo.py
```

## Extend It

- Swap `MockLLM` for a real model client.
- Add pattern-specific evaluations in `evaluation/`.
- Add tracing fields from `observability/trace-schema.json`.
