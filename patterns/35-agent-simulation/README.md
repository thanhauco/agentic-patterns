# 35. Agent Simulation

Use agents to simulate users, organizations, markets, incidents, or scenarios.

## Use When

- You need synthetic behavior for testing.
- Scenario exploration is cheaper than live trials.

## Minimal Architecture

```mermaid
flowchart LR
    User[User or Event] --> Agent[Agent Simulation]
    Agent --> State[(State)]
    Agent --> Tools[Tools or Models]
    Agent --> Output[Result]
```

## Implementation Notes

- Calibrate personas against real data.
- Separate simulation assumptions from findings.

## Production Checks

- Avoid treating synthetic output as ground truth.
- Track scenario seeds.

## Run The Demo

```powershell
agentic-pattern 35-agent-simulation
python patterns/35-agent-simulation/demo.py
```

## Extend It

- Swap `MockLLM` for a real model client.
- Add pattern-specific evaluations in `evaluation/`.
- Add tracing fields from `observability/trace-schema.json`.
