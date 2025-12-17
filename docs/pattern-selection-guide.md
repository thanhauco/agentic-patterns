# Pattern Selection Guide

Start with the simplest pattern that gives you enough observability and control.

| Need | Start With | Upgrade When |
|---|---|---|
| A predictable transformation | Prompt Chaining | Steps need tools or retries. |
| Different task types | Router Pattern | Routes need their own state and tools. |
| Tool use with observations | ReAct | You need durable state or human approval. |
| Knowledge grounding | RAG | Relationships matter more than documents. |
| Multiple specialties | Supervisor | Coordination becomes bottlenecked. |
| Long-running work | Checkpointing | Runs need repair or self-improvement. |
| Platform scale | Agent Operating System | Many teams need shared runtime services. |
