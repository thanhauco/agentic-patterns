# 05. Critic Revise

Use a distinct critic role to review output before a reviser produces the final answer.

## Use When

- You want role separation.
- A domain rubric exists.

## Minimal Architecture

```mermaid
flowchart LR
    User[User or Event] --> Agent[Critic Revise]
    Agent --> State[(State)]
    Agent --> Tools[Tools or Models]
    Agent --> Output[Result]
```

## Implementation Notes

- Give the critic a rubric.
- Keep critic output structured and terse.

## Production Checks

- Store critic findings.
- Block release on high-severity findings.

## Run The Demo

```powershell
agentic-pattern 05-critic-revise
python patterns/05-critic-revise/demo.py
```

## Extend It

- Swap `MockLLM` for a real model client.
- Add pattern-specific evaluations in `evaluation/`.
- Add tracing fields from `observability/trace-schema.json`.
