# LangGraph

LangGraph is a natural fit for agent patterns that need explicit state, loops, checkpoints, and human approval.

## Best Pattern Matches

- Planner Executor
- ReAct
- Supervisor
- Human in Loop
- Checkpointing
- Self Healing

## Porting Shape

Map each pattern step to a graph node, shared run state to a typed state object, and routing decisions to conditional edges. Add checkpoints at graph boundaries where work can pause or resume.
