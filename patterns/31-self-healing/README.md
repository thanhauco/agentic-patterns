# 31. Self Healing

Detect failures, diagnose likely causes, and automatically retry or repair when safe.

## Use When

- Failures are common and recoverable.
- Repair policies can be bounded.

## Minimal Architecture

```mermaid
flowchart LR
    User[User or Event] --> Agent[Self Healing]
    Agent --> State[(State)]
    Agent --> Tools[Tools or Models]
    Agent --> Output[Result]
```

## Implementation Notes

- Classify errors before retrying.
- Prefer narrow repairs over broad restarts.

## Production Checks

- Cap retry budgets.
- Surface repeated failures to humans.

## Run The Demo

```powershell
agentic-pattern 31-self-healing
python patterns/31-self-healing/demo.py
```

## Extend It

- Swap `MockLLM` for a real model client.
- Add pattern-specific evaluations in `evaluation/`.
- Add tracing fields from `observability/trace-schema.json`.
