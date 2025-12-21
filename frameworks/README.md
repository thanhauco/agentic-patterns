# Framework Adaptation Notes

The examples in [../patterns](../patterns) are dependency-light so the patterns are easy to inspect. Use these framework folders when you want to port the same design into a production orchestration library.

| Framework | Best Fit |
|---|---|
| LangGraph | Stateful graphs, cycles, checkpoints, and human approval. |
| CrewAI | Role-based teams and task delegation. |
| AutoGen | Conversational multi-agent systems and group chats. |
| OpenAI Agents | Tools, handoffs, guardrails, tracing, and hosted agent runtimes. |
| Semantic Kernel | Enterprise skills, planners, memory, and connectors. |
| Haystack | Search, document stores, and RAG pipelines. |
| LlamaIndex | Indexes, query engines, tools, and data-aware agents. |
| Pydantic AI | Typed Python agents, structured outputs, and dependency injection. |

## Porting Rule

Keep the pattern's state shape, tool contracts, trace fields, and evaluation cases stable while swapping only the orchestration runtime.
