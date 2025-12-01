# Agentic Patterns Zoo

A practical repository for mastering Agentic AI Engineering through runnable examples, design notes, and implementation templates for the major patterns behind modern AI systems such as Cursor, Claude Code, Devin, Manus, OpenHands, AutoGPT, LangGraph, CrewAI, and enterprise agent platforms.

The goal is not one impressive demo. The goal is a map of reusable patterns you can combine, evaluate, observe, and productionize.

## Quick Start

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -e .
agentic-pattern 01-prompt-chaining
agentic-pattern 11-rag
agentic-pattern 22-code-agent
```

Every example runs with the built-in deterministic `MockLLM`. To use a real model, implement the `LLMClient` protocol in [src/agentic_patterns/llm.py](src/agentic_patterns/llm.py) or adapt one of the framework folders.

## Repository Map

- [patterns](patterns): 36 agentic AI patterns, each with a README and runnable example.
- [frameworks](frameworks): notes for implementing the same ideas in common frameworks.
- [infrastructure](infrastructure): deployment, secrets, queues, storage, and runtime topology notes.
- [observability](observability): trace schema, logs, metrics, and debugging guidance.
- [evaluation](evaluation): test sets, rubrics, regression gates, and qualitative review loops.
- [benchmarks](benchmarks): latency, cost, quality, and reliability benchmark templates.
- [datasets](datasets): tiny local datasets used by examples.
- [docs](docs): architecture guides, pattern selection, and governance.
- [ui](ui): placeholder for future dashboards and operator consoles.

## Pattern Catalog

| # | Pattern | Best For |
|---|---|---|
| 01 | Prompt Chaining | Stepwise transformations where each step has a clear contract. |
| 02 | Router Pattern | Sending tasks to specialized prompts, tools, or agents. |
| 03 | Planner Executor | Separating strategy from action execution. |
| 04 | Reflection | Having the model inspect and improve its own output. |
| 05 | Critic Revise | Using a separate critic role before finalizing. |
| 06 | Self Consistency | Sampling multiple answers and selecting the most stable result. |
| 07 | ReAct | Interleaving reasoning, action, and observation. |
| 08 | Tool Use | Calling external capabilities under model control. |
| 09 | Function Calling | Typed tool invocation through schemas. |
| 10 | Memory | Short-term, long-term, episodic, and semantic recall. |
| 11 | RAG | Retrieval augmented generation over document chunks. |
| 12 | GraphRAG | Retrieval over entities and relationships. |
| 13 | Multi Agent | Collaboration between specialized agents. |
| 14 | Supervisor | A controller coordinates worker agents. |
| 15 | Hierarchical Agents | Manager, lead, and worker layers. |
| 16 | Swarm | Decentralized agent coordination. |
| 17 | Voting | Ensemble decision making. |
| 18 | Debate | Opposing agents surface tradeoffs. |
| 19 | Tree of Thoughts | Search over branching reasoning paths. |
| 20 | Graph of Thoughts | Reusable reasoning nodes with dependencies. |
| 21 | MCTS | Explore/exploit search for hard decisions. |
| 22 | Code Agent | Inspect, edit, test, and iterate on code. |
| 23 | Browser Agent | Navigate and extract information from web UIs. |
| 24 | Computer Use | Control desktop or remote environments. |
| 25 | Research Agent | Gather, synthesize, and cite information. |
| 26 | Deep Research | Long-running research with decomposition and verification. |
| 27 | Workflow Agent | Deterministic workflow plus model decisions. |
| 28 | Event Driven | Agents triggered by events and messages. |
| 29 | Human in Loop | Human approval, correction, and escalation. |
| 30 | Checkpointing | Durable state and resumable execution. |
| 31 | Self Healing | Detect failures and repair or retry. |
| 32 | Self Improving | Learn from feedback and evaluation. |
| 33 | Agent Memory OS | Memory as a first-class subsystem. |
| 34 | Agent Marketplace | Discoverable agents, tools, and capability contracts. |
| 35 | Agent Simulation | Simulate users, markets, teams, or systems. |
| 36 | Agent Operating System | Shared runtime for many agents and tools. |

## How To Use This Repo

1. Start with [docs/pattern-selection-guide.md](docs/pattern-selection-guide.md) to choose a pattern.
2. Run the matching example from [patterns](patterns).
3. Add tracing using [observability](observability).
4. Add tests and rubrics from [evaluation](evaluation).
5. Benchmark changes with [benchmarks](benchmarks).
6. Port the pattern into a framework from [frameworks](frameworks) when you need production orchestration.

## Design Principles

- Keep the model boundary explicit.
- Make tools typed, observable, and least-privileged.
- Separate deterministic control flow from probabilistic model decisions.
- Treat memory and retrieval as engineered systems, not magic context stuffing.
- Evaluate every pattern with task success, cost, latency, reliability, and human review.
