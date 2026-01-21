# 03. Planner Executor

Use one component to create a plan and another to execute concrete steps.

## Use When

- The task has multiple actions.
- Execution should be constrained by an approved plan.

## Minimal Architecture

```mermaid
flowchart LR
    User[User or Event] --> Agent[Planner Executor]
    Agent --> State[(State)]
    Agent --> Tools[Tools or Models]
    Agent --> Output[Result]
```

## Implementation Notes

- Represent plans as structured data.
- Let the executor report observations after each action.

## Production Checks

- Persist plan state.
- Allow replanning when observations invalidate assumptions.

## Run The Demo

```powershell
agentic-pattern 03-planner-executor
python patterns/03-planner-executor/demo.py
```

## Extend It

- Swap `MockLLM` for a real model client.
- Add pattern-specific evaluations in `evaluation/`.
- Add tracing fields from `observability/trace-schema.json`.
