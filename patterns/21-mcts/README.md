# 21. MCTS

Use Monte Carlo Tree Search to balance exploration and exploitation across possible actions.

## Use When

- Action spaces are large.
- You can simulate or score partial outcomes.

## Minimal Architecture

```mermaid
flowchart LR
    User[User or Event] --> Agent[MCTS]
    Agent --> State[(State)]
    Agent --> Tools[Tools or Models]
    Agent --> Output[Result]
```

## Implementation Notes

- Define selection, expansion, simulation, and backpropagation.
- Keep simulations cheap.

## Production Checks

- Set rollout budgets.
- Make reward functions transparent.

## Run The Demo

```powershell
agentic-pattern 21-mcts
python patterns/21-mcts/demo.py
```

## Extend It

- Swap `MockLLM` for a real model client.
- Add pattern-specific evaluations in `evaluation/`.
- Add tracing fields from `observability/trace-schema.json`.
