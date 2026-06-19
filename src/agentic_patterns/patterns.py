from __future__ import annotations

import json
import random
from dataclasses import dataclass
from pathlib import Path
from typing import Callable

from .evaluation import aggregate, exact_contains
from .graph import demo_graph
from .llm import LLMClient, default_llm
from .memory import InMemoryStore
from .retrieval import KeywordRetriever, demo_documents
from .tools import demo_tools


@dataclass(frozen=True)
class Pattern:
    id: str
    slug: str
    title: str
    summary: str
    use_when: list[str]
    implementation_notes: list[str]
    production_checks: list[str]
    demo_kind: str

    @property
    def folder(self) -> str:
        return f"{self.id}-{self.slug}"


PATTERNS: list[Pattern] = [
    Pattern(
        "01",
        "prompt-chaining",
        "Prompt Chaining",
        "Break a task into sequential prompts where each step consumes the previous step's output.",
        ["The task has stable intermediate artifacts.", "Each step can be tested independently."],
        ["Name every step and define its input/output contract.", "Validate intermediate results before continuing."],
        ["Trace every chain step.", "Add retries at step boundaries, not around the whole chain."],
        "chain",
    ),
    Pattern(
        "02",
        "router-pattern",
        "Router Pattern",
        "Classify intent and send work to the best specialized handler, prompt, model, or agent.",
        ["Requests fall into recognizable categories.", "Specialized handlers outperform one large prompt."],
        ["Keep routing labels explicit.", "Log confidence and fallback decisions."],
        ["Measure misroute rate.", "Provide a safe default route."],
        "router",
    ),
    Pattern(
        "03",
        "planner-executor",
        "Planner Executor",
        "Use one component to create a plan and another to execute concrete steps.",
        ["The task has multiple actions.", "Execution should be constrained by an approved plan."],
        ["Represent plans as structured data.", "Let the executor report observations after each action."],
        ["Persist plan state.", "Allow replanning when observations invalidate assumptions."],
        "plan",
    ),
    Pattern(
        "04",
        "reflection",
        "Reflection",
        "Ask the model to inspect its own output, identify weaknesses, and produce an improved version.",
        ["Quality improves with critique.", "The task is subjective or underspecified."],
        ["Separate draft, reflection, and final prompts.", "Ask for actionable defects, not vague judgment."],
        ["Cap reflection loops.", "Track whether reflection actually improves eval scores."],
        "reflect",
    ),
    Pattern(
        "05",
        "critic-revise",
        "Critic Revise",
        "Use a distinct critic role to review output before a reviser produces the final answer.",
        ["You want role separation.", "A domain rubric exists."],
        ["Give the critic a rubric.", "Keep critic output structured and terse."],
        ["Store critic findings.", "Block release on high-severity findings."],
        "critic",
    ),
    Pattern(
        "06",
        "self-consistency",
        "Self Consistency",
        "Generate multiple candidate answers and choose the most consistent or highest-scoring result.",
        ["Reasoning may vary between samples.", "Cost of extra samples is acceptable."],
        ["Use independent samples.", "Vote on normalized answers or rubric scores."],
        ["Monitor cost multiplier.", "Prefer smaller ensembles when confidence is high."],
        "vote",
    ),
    Pattern(
        "07",
        "react",
        "ReAct",
        "Interleave reasoning, tool action, and observation to solve tasks incrementally.",
        ["The agent needs tools.", "Observations should change the next step."],
        ["Keep thoughts private in production logs if needed.", "Parse action names and arguments strictly."],
        ["Limit tool calls.", "Record action/observation pairs."],
        "react",
    ),
    Pattern(
        "08",
        "tool-use",
        "Tool Use",
        "Let an agent invoke external capabilities such as search, ticketing, databases, or code execution.",
        ["The model needs current data or side effects.", "A deterministic API can do part of the work."],
        ["Describe tool affordances clearly.", "Validate tool inputs and outputs."],
        ["Apply least privilege.", "Add audit logs for every side effect."],
        "tool",
    ),
    Pattern(
        "09",
        "function-calling",
        "Function Calling",
        "Expose typed functions so the model returns structured invocations rather than free text.",
        ["You need schema-valid arguments.", "Tools are stable and versioned."],
        ["Use JSON schemas.", "Treat model arguments as untrusted input."],
        ["Version function contracts.", "Reject invalid payloads before execution."],
        "function",
    ),
    Pattern(
        "10",
        "memory",
        "Memory",
        "Persist useful facts, episodes, and preferences across turns or sessions.",
        ["User or task context matters over time.", "Recall improves outcomes."],
        ["Separate working, episodic, semantic, and preference memory.", "Write memories deliberately."],
        ["Support deletion and correction.", "Evaluate retrieval precision."],
        "memory",
    ),
    Pattern(
        "11",
        "rag",
        "RAG",
        "Retrieve relevant context from documents before generating an answer.",
        ["Knowledge changes often.", "Answers must cite or ground in sources."],
        ["Chunk for meaning, not only token count.", "Rerank before generation when quality matters."],
        ["Evaluate retrieval and answer quality separately.", "Track source coverage."],
        "rag",
    ),
    Pattern(
        "12",
        "graphrag",
        "GraphRAG",
        "Retrieve over entities, relationships, and communities instead of only text chunks.",
        ["Questions depend on relationships.", "A corpus has entities worth modeling."],
        ["Extract entities and edges.", "Combine graph neighborhoods with text evidence."],
        ["Version graph extraction prompts.", "Monitor stale relationships."],
        "graphrag",
    ),
    Pattern(
        "13",
        "multi-agent",
        "Multi Agent",
        "Coordinate several specialized agents to solve a task collaboratively.",
        ["Specialized roles are useful.", "Work can be split without losing coherence."],
        ["Define agent contracts.", "Use a shared task state."],
        ["Measure coordination overhead.", "Prevent unbounded agent chatter."],
        "multi_agent",
    ),
    Pattern(
        "14",
        "supervisor",
        "Supervisor",
        "Use a controller agent to assign tasks, inspect results, and decide next actions.",
        ["You need centralized control.", "Workers should remain narrow."],
        ["Give the supervisor routing and acceptance criteria.", "Keep workers stateless when possible."],
        ["Log delegation decisions.", "Add escalation paths."],
        "supervisor",
    ),
    Pattern(
        "15",
        "hierarchical-agents",
        "Hierarchical Agents",
        "Organize agents into manager, lead, and worker layers for large tasks.",
        ["Tasks require decomposition at several levels.", "Different scopes need different context windows."],
        ["Push decisions to the lowest competent layer.", "Use compact status reports between layers."],
        ["Detect bottlenecks at manager nodes.", "Track accountability for each artifact."],
        "hierarchy",
    ),
    Pattern(
        "16",
        "swarm",
        "Swarm",
        "Let peer agents coordinate through local rules and shared state without a single controller.",
        ["Exploration benefits from parallel diversity.", "Central orchestration is too rigid."],
        ["Use simple local rules.", "Share only compact signals."],
        ["Bound concurrency.", "Prevent duplicate work."],
        "swarm",
    ),
    Pattern(
        "17",
        "voting",
        "Voting",
        "Collect decisions from multiple agents, prompts, or models and choose by voting or scoring.",
        ["Independent judgments reduce variance.", "Final selection can be automated."],
        ["Normalize candidates before voting.", "Use tie-breakers."],
        ["Watch correlated failures.", "Log dissenting votes for audits."],
        "vote",
    ),
    Pattern(
        "18",
        "debate",
        "Debate",
        "Use adversarial or structured discussion to surface assumptions and improve decisions.",
        ["Tradeoffs matter.", "You need stronger reasoning before action."],
        ["Assign positions and evidence requirements.", "End with a judge or rubric."],
        ["Limit rounds.", "Avoid optimizing for rhetorical style over correctness."],
        "debate",
    ),
    Pattern(
        "19",
        "tree-of-thoughts",
        "Tree of Thoughts",
        "Search a tree of intermediate reasoning states and select promising branches.",
        ["Greedy reasoning gets stuck.", "Intermediate states can be scored."],
        ["Generate branches at decision points.", "Prune low-value branches early."],
        ["Track branching factor and cost.", "Use deterministic validators when available."],
        "tree",
    ),
    Pattern(
        "20",
        "graph-of-thoughts",
        "Graph of Thoughts",
        "Represent reasoning as reusable graph nodes that can merge, revise, or depend on each other.",
        ["Reasoning paths share subproblems.", "You need non-linear workflows."],
        ["Make nodes typed.", "Cache reusable node outputs."],
        ["Detect cycles.", "Record dependency provenance."],
        "thought_graph",
    ),
    Pattern(
        "21",
        "mcts",
        "MCTS",
        "Use Monte Carlo Tree Search to balance exploration and exploitation across possible actions.",
        ["Action spaces are large.", "You can simulate or score partial outcomes."],
        ["Define selection, expansion, simulation, and backpropagation.", "Keep simulations cheap."],
        ["Set rollout budgets.", "Make reward functions transparent."],
        "mcts",
    ),
    Pattern(
        "22",
        "code-agent",
        "Code Agent",
        "Inspect code, plan edits, apply changes, run tests, and iterate from failures.",
        ["Tasks require repository context.", "Tool use and verification are essential."],
        ["Separate read, edit, and verify phases.", "Keep patches small."],
        ["Sandbox commands.", "Never hide failing verification."],
        "code",
    ),
    Pattern(
        "23",
        "browser-agent",
        "Browser Agent",
        "Navigate web pages, read state, operate controls, and extract information.",
        ["Work happens in a browser UI.", "APIs are unavailable or insufficient."],
        ["Prefer semantic selectors.", "Wait for page state, not arbitrary sleeps."],
        ["Mask secrets and PII.", "Capture screenshots on failures."],
        "browser",
    ),
    Pattern(
        "24",
        "computer-use",
        "Computer Use",
        "Operate a desktop or remote environment through screen, keyboard, and mouse actions.",
        ["The target has no API.", "Tasks span multiple desktop apps."],
        ["Use visual grounding.", "Confirm destructive actions with a human."],
        ["Run in isolated environments.", "Record action traces."],
        "computer",
    ),
    Pattern(
        "25",
        "research-agent",
        "Research Agent",
        "Search, read, extract claims, synthesize findings, and preserve source provenance.",
        ["Questions need external evidence.", "The answer should be sourced."],
        ["Separate search, reading, note-taking, and synthesis.", "Track source reliability."],
        ["Detect source conflicts.", "Cite claims back to evidence."],
        "research",
    ),
    Pattern(
        "26",
        "deep-research",
        "Deep Research",
        "Run long-horizon research with decomposition, iterative search, verification, and synthesis.",
        ["The topic is broad or ambiguous.", "A shallow search is insufficient."],
        ["Maintain a research plan and evidence table.", "Revisit queries as knowledge improves."],
        ["Checkpoint progress.", "Expose uncertainty and unresolved questions."],
        "deep_research",
    ),
    Pattern(
        "27",
        "workflow-agent",
        "Workflow Agent",
        "Embed model decisions inside deterministic business workflows.",
        ["Compliance requires predictable steps.", "Only parts of a process need AI judgment."],
        ["Use state machines or DAGs.", "Keep approvals and side effects explicit."],
        ["Version workflows.", "Add replayable run histories."],
        "workflow",
    ),
    Pattern(
        "28",
        "event-driven",
        "Event Driven",
        "Trigger agents from queues, webhooks, schedules, or stream events.",
        ["Work arrives asynchronously.", "The system should scale with event volume."],
        ["Define event schemas.", "Make handlers idempotent."],
        ["Use dead-letter queues.", "Track event lag and retries."],
        "event",
    ),
    Pattern(
        "29",
        "human-in-loop",
        "Human in Loop",
        "Ask a human to approve, correct, or provide missing judgment at important points.",
        ["Risk is high.", "Human preferences or authority are required."],
        ["Ask precise questions.", "Resume cleanly after human input."],
        ["Record approvals.", "Escalate on timeout."],
        "human",
    ),
    Pattern(
        "30",
        "checkpointing",
        "Checkpointing",
        "Persist agent state so runs can pause, resume, replay, or recover after failure.",
        ["Tasks are long-running.", "Failures should not lose progress."],
        ["Serialize state at meaningful boundaries.", "Make checkpoints schema-versioned."],
        ["Test resume paths.", "Keep sensitive data out of raw checkpoints."],
        "checkpoint",
    ),
    Pattern(
        "31",
        "self-healing",
        "Self Healing",
        "Detect failures, diagnose likely causes, and automatically retry or repair when safe.",
        ["Failures are common and recoverable.", "Repair policies can be bounded."],
        ["Classify errors before retrying.", "Prefer narrow repairs over broad restarts."],
        ["Cap retry budgets.", "Surface repeated failures to humans."],
        "heal",
    ),
    Pattern(
        "32",
        "self-improving",
        "Self Improving",
        "Use feedback, evaluations, and run history to improve prompts, tools, memory, or policies.",
        ["You collect feedback over time.", "There is a measurable success criterion."],
        ["Separate online behavior from offline improvement.", "Review changes before promotion."],
        ["Use regression suites.", "Track improvement provenance."],
        "improve",
    ),
    Pattern(
        "33",
        "agent-memory-os",
        "Agent Memory OS",
        "Treat memory as a managed subsystem with policies, indexes, scopes, and lifecycle controls.",
        ["Many agents share memory.", "Governance and recall quality matter."],
        ["Define memory scopes and write policies.", "Index memories by task, user, and entity."],
        ["Support privacy controls.", "Evaluate memory freshness and precision."],
        "memory_os",
    ),
    Pattern(
        "34",
        "agent-marketplace",
        "Agent Marketplace",
        "Expose agents and tools through discoverable capability manifests and trust policies.",
        ["Teams need reusable agents.", "Capabilities should be selected dynamically."],
        ["Publish capability cards.", "Include auth, cost, and risk metadata."],
        ["Review marketplace submissions.", "Monitor usage and abuse."],
        "marketplace",
    ),
    Pattern(
        "35",
        "agent-simulation",
        "Agent Simulation",
        "Use agents to simulate users, organizations, markets, incidents, or scenarios.",
        ["You need synthetic behavior for testing.", "Scenario exploration is cheaper than live trials."],
        ["Calibrate personas against real data.", "Separate simulation assumptions from findings."],
        ["Avoid treating synthetic output as ground truth.", "Track scenario seeds."],
        "simulation",
    ),
    Pattern(
        "36",
        "agent-operating-system",
        "Agent Operating System",
        "Provide shared runtime services for agents: identity, memory, tools, scheduling, policy, and observability.",
        ["Many agents must run together.", "Platform capabilities should be reused."],
        ["Define runtime APIs.", "Separate tenant, user, and agent identity."],
        ["Enforce policy centrally.", "Make runs inspectable and replayable."],
        "agent_os",
    ),
]

PATTERN_BY_FOLDER = {pattern.folder: pattern for pattern in PATTERNS}


def find_pattern(name: str) -> Pattern:
    normalized = name.lower().strip()
    for pattern in PATTERNS:
        if normalized in {pattern.id, pattern.slug, pattern.folder, pattern.title.lower()}:
            return pattern
    choices = ", ".join(pattern.folder for pattern in PATTERNS)
    raise KeyError(f"Unknown pattern '{name}'. Available patterns: {choices}")


def run_pattern(name: str, task: str | None = None, llm: LLMClient | None = None) -> str:
    pattern = find_pattern(name)
    client = llm or default_llm()
    task_text = task or "Design an agent that can research a topic, use tools, and produce a cited brief."
    runner = DEMO_RUNNERS[pattern.demo_kind]
    return runner(pattern, task_text, client)


def _chain(pattern: Pattern, task: str, llm: LLMClient) -> str:
    outline = llm.complete(f"Create an outline for: {task}", system="Step 1 outline")
    draft = llm.complete(f"Draft from outline: {outline}", system="Step 2 draft")
    final = llm.complete(f"Polish the draft: {draft}", system="Step 3 final")
    return _format(pattern, ["outline", outline, "draft", draft, "final", final])


def _router(pattern: Pattern, task: str, llm: LLMClient) -> str:
    routes = {"research": "ResearchAgent", "code": "CodeAgent", "ops": "WorkflowAgent"}
    route = "research" if "research" in task.lower() else "code" if "code" in task.lower() else "ops"
    response = llm.complete(task, system=f"Routed to {routes[route]}")
    return _format(pattern, ["route", route, "handler", routes[route], "response", response])


def _plan(pattern: Pattern, task: str, llm: LLMClient) -> str:
    plan = ["clarify objective", "choose tools", "execute", "verify", "summarize"]
    observations = [llm.complete(f"Execute step: {step} for {task}") for step in plan]
    return _format(pattern, ["plan", plan, "observations", observations])


def _reflect(pattern: Pattern, task: str, llm: LLMClient) -> str:
    draft = llm.complete(task, system="draft")
    reflection = llm.complete(f"Find defects in this draft: {draft}", system="reflection")
    final = llm.complete(f"Revise using this reflection: {reflection}\nDraft: {draft}", system="final")
    return _format(pattern, ["draft", draft, "reflection", reflection, "final", final])


def _critic(pattern: Pattern, task: str, llm: LLMClient) -> str:
    draft = llm.complete(task, system="writer")
    critique = llm.complete(f"Rubric: accurate, complete, concise. Review: {draft}", system="critic")
    revision = llm.complete(f"Revise after critique: {critique}\n{draft}", system="reviser")
    return _format(pattern, ["draft", draft, "critique", critique, "revision", revision])


def _vote(pattern: Pattern, task: str, llm: LLMClient) -> str:
    candidates = [llm.complete(f"Candidate {index}: {task}") for index in range(1, 4)]
    winner = max(candidates, key=lambda candidate: candidate.count("agent"))
    return _format(pattern, ["candidates", candidates, "winner", winner])


def _react(pattern: Pattern, task: str, llm: LLMClient) -> str:
    tools = demo_tools()
    thought = llm.complete(f"What tool helps with: {task}")
    observation = tools.call("search_docs", {"query": "agent observability"})
    final = llm.complete(f"Observation: {observation}. Answer task: {task}")
    return _format(pattern, ["thought", thought, "action", "search_docs", "observation", observation, "final", final])


def _tool(pattern: Pattern, task: str, llm: LLMClient) -> str:
    tools = demo_tools()
    result = tools.call("create_task", {"title": f"Follow up on {task[:40]}"})
    response = llm.complete(f"Tool result: {result}. Explain next step.")
    return _format(pattern, ["available_tools", tools.describe(), "tool_result", result, "response", response])


def _function(pattern: Pattern, task: str, llm: LLMClient) -> str:
    call = {"name": "create_task", "arguments": {"title": f"Review: {task[:48]}"}}
    result = demo_tools().call(call["name"], call["arguments"])
    return _format(pattern, ["function_call", call, "result", result, "summary", llm.complete(str(result))])


def _memory(pattern: Pattern, task: str, llm: LLMClient) -> str:
    store = InMemoryStore()
    store.put("preference", "User prefers explicit evaluation gates.", kind="preference")
    store.put("project", "Agentic systems need observability and tool safety.", kind="semantic")
    recalled = store.search(task + " evaluation observability")
    answer = llm.complete(f"Use memories {recalled} to answer: {task}")
    return _format(pattern, ["recalled", [item.__dict__ for item in recalled], "answer", answer])


def _rag(pattern: Pattern, task: str, llm: LLMClient) -> str:
    retriever = KeywordRetriever(demo_documents())
    docs = retriever.search(task + " RAG retrieval generation citations")
    context = "\n".join(f"[{doc.id}] {doc.text}" for doc in docs)
    answer = llm.complete(f"Context:\n{context}\nTask: {task}", system="grounded answer")
    return _format(pattern, ["documents", [doc.__dict__ for doc in docs], "answer", answer])


def _graphrag(pattern: Pattern, task: str, llm: LLMClient) -> str:
    neighborhood = demo_graph().neighborhood("GraphRAG")
    facts = [edge.__dict__ for edge in neighborhood]
    answer = llm.complete(f"Graph facts: {facts}. Task: {task}")
    return _format(pattern, ["graph_neighborhood", facts, "answer", answer])


def _multi_agent(pattern: Pattern, task: str, llm: LLMClient) -> str:
    roles = ["researcher", "architect", "evaluator"]
    outputs = {role: llm.complete(task, system=role) for role in roles}
    synthesis = llm.complete(json.dumps(outputs), system="synthesizer")
    return _format(pattern, ["agent_outputs", outputs, "synthesis", synthesis])


def _supervisor(pattern: Pattern, task: str, llm: LLMClient) -> str:
    assignments = {"researcher": "collect evidence", "builder": "draft implementation", "evaluator": "score output"}
    results = {agent: llm.complete(f"{job}: {task}") for agent, job in assignments.items()}
    decision = llm.complete(f"Inspect worker results: {results}", system="supervisor")
    return _format(pattern, ["assignments", assignments, "results", results, "decision", decision])


def _hierarchy(pattern: Pattern, task: str, llm: LLMClient) -> str:
    manager = llm.complete(f"Break into workstreams: {task}", system="manager")
    lead = llm.complete(f"Turn workstreams into tasks: {manager}", system="team lead")
    worker = llm.complete(f"Execute first task: {lead}", system="worker")
    return _format(pattern, ["manager", manager, "lead", lead, "worker", worker])


def _swarm(pattern: Pattern, task: str, llm: LLMClient) -> str:
    signals = [llm.complete(f"Explore angle {i}: {task}") for i in range(1, 5)]
    shared_state = {"best_signal": min(signals, key=len), "visited": len(signals)}
    return _format(pattern, ["signals", signals, "shared_state", shared_state])


def _debate(pattern: Pattern, task: str, llm: LLMClient) -> str:
    pro = llm.complete(task, system="advocate")
    con = llm.complete(task, system="skeptic")
    judge = llm.complete(f"Advocate: {pro}\nSkeptic: {con}", system="judge")
    return _format(pattern, ["advocate", pro, "skeptic", con, "judge", judge])


def _tree(pattern: Pattern, task: str, llm: LLMClient) -> str:
    branches = [llm.complete(f"Branch {i}: solve {task}") for i in range(1, 4)]
    scores = [len(branch) % 10 for branch in branches]
    return _format(pattern, ["branches", branches, "scores", scores, "selected", branches[scores.index(max(scores))]])


def _thought_graph(pattern: Pattern, task: str, llm: LLMClient) -> str:
    nodes = {
        "requirements": llm.complete(f"Extract requirements: {task}"),
        "risks": llm.complete(f"Find risks: {task}"),
    }
    nodes["solution"] = llm.complete(f"Use nodes {nodes} to propose solution")
    return _format(pattern, ["nodes", nodes, "edges", [("requirements", "solution"), ("risks", "solution")]])


def _mcts(pattern: Pattern, task: str, llm: LLMClient) -> str:
    rng = random.Random(7)
    actions = ["retrieve", "delegate", "ask_human", "execute_tool"]
    visits = {action: rng.randint(1, 10) for action in actions}
    rewards = {action: round(rng.random(), 2) for action in actions}
    selected = max(actions, key=lambda action: rewards[action] + visits[action] / 100)
    explanation = llm.complete(f"Selected {selected} for {task} with rewards {rewards}")
    return _format(pattern, ["visits", visits, "rewards", rewards, "selected", selected, "explanation", explanation])


def _code(pattern: Pattern, task: str, llm: LLMClient) -> str:
    repo_files = ["README.md", "src/agent.py", "tests/test_agent.py"]
    plan = llm.complete(f"Plan a safe code change for {task} in files {repo_files}")
    verify = ["format", "unit tests", "smoke run"]
    return _format(pattern, ["repo_files", repo_files, "edit_plan", plan, "verification", verify])


def _browser(pattern: Pattern, task: str, llm: LLMClient) -> str:
    steps = ["open page", "locate search box", "type query", "read results", "extract answer"]
    summary = llm.complete(f"Browser steps {steps} for {task}")
    return _format(pattern, ["browser_steps", steps, "summary", summary])


def _computer(pattern: Pattern, task: str, llm: LLMClient) -> str:
    actions = ["observe screen", "choose target", "click", "type", "verify visual state"]
    safety = ["sandbox", "confirm destructive actions", "record trace"]
    return _format(pattern, ["actions", actions, "safety", safety, "plan", llm.complete(task)])


def _research(pattern: Pattern, task: str, llm: LLMClient) -> str:
    notes = ["source A: pattern catalog", "source B: evaluation guide", "source C: ops checklist"]
    synthesis = llm.complete(f"Synthesize sourced notes {notes} for {task}")
    return _format(pattern, ["notes", notes, "synthesis", synthesis])


def _deep_research(pattern: Pattern, task: str, llm: LLMClient) -> str:
    plan = ["scope", "search", "read", "cross-check", "synthesize", "review gaps"]
    evidence_table = [{"claim": "agents need evals", "source": "evaluation guide", "confidence": "high"}]
    report = llm.complete(f"Plan {plan}, evidence {evidence_table}, task {task}")
    return _format(pattern, ["plan", plan, "evidence_table", evidence_table, "report", report])


def _workflow(pattern: Pattern, task: str, llm: LLMClient) -> str:
    states = ["received", "classified", "approved", "executed", "verified", "closed"]
    decision = llm.complete(f"Classify workflow route for {task}")
    return _format(pattern, ["states", states, "model_decision", decision])


def _event(pattern: Pattern, task: str, llm: LLMClient) -> str:
    event = {"type": "agent.task.created", "id": "evt-001", "payload": {"task": task}}
    handler_result = llm.complete(f"Handle event {event}")
    return _format(pattern, ["event", event, "handler_result", handler_result, "idempotency_key", event["id"]])


def _human(pattern: Pattern, task: str, llm: LLMClient) -> str:
    checkpoint = {"question": "Approve tool execution?", "risk": "medium", "default": "pause"}
    after_approval = llm.complete(f"Human approved checkpoint {checkpoint}. Continue {task}")
    return _format(pattern, ["checkpoint", checkpoint, "after_approval", after_approval])


def _checkpoint(pattern: Pattern, task: str, llm: LLMClient) -> str:
    state = {"run_id": "run-001", "step": "retrieve", "task": task, "version": 1}
    resumed = llm.complete(f"Resume from checkpoint {state}")
    return _format(pattern, ["checkpoint", state, "resumed_output", resumed])


def _heal(pattern: Pattern, task: str, llm: LLMClient) -> str:
    failure = {"error": "tool_timeout", "retryable": True}
    repair = "retry_with_backoff" if failure["retryable"] else "escalate"
    return _format(pattern, ["failure", failure, "repair_policy", repair, "note", llm.complete(str(failure))])


def _improve(pattern: Pattern, task: str, llm: LLMClient) -> str:
    before = exact_contains("baseline", llm.complete(task), ["agent", "evaluation", "tool"])
    after = exact_contains("candidate", llm.complete(task + " include evaluation and tool safety"), ["agent", "evaluation", "tool"])
    return _format(pattern, ["scores", [before.__dict__, after.__dict__], "aggregate", aggregate([before, after]).__dict__])


def _memory_os(pattern: Pattern, task: str, llm: LLMClient) -> str:
    policies = {"working": "expire quickly", "semantic": "review before write", "preference": "user editable"}
    indexes = ["user_id", "project_id", "entity", "embedding"]
    answer = llm.complete(f"Memory policies {policies}, indexes {indexes}, task {task}")
    return _format(pattern, ["policies", policies, "indexes", indexes, "answer", answer])


def _marketplace(pattern: Pattern, task: str, llm: LLMClient) -> str:
    manifest = {"agent": "researcher", "capabilities": ["search", "summarize"], "risk": "read-only"}
    selection = llm.complete(f"Choose marketplace agent for {task}: {manifest}")
    return _format(pattern, ["manifest", manifest, "selection", selection])


def _simulation(pattern: Pattern, task: str, llm: LLMClient) -> str:
    personas = ["expert user", "new user", "operator"]
    scenarios = {persona: llm.complete(task, system=f"simulate {persona}") for persona in personas}
    return _format(pattern, ["personas", personas, "scenario_outputs", scenarios])


def _agent_os(pattern: Pattern, task: str, llm: LLMClient) -> str:
    services = ["identity", "scheduler", "tool registry", "memory", "policy", "tracing"]
    run_record = {"agent": "researcher", "tenant": "demo", "services": services}
    return _format(pattern, ["runtime_services", services, "run_record", run_record, "summary", llm.complete(task)])


DEMO_RUNNERS: dict[str, Callable[[Pattern, str, LLMClient], str]] = {
    "chain": _chain,
    "router": _router,
    "plan": _plan,
    "reflect": _reflect,
    "critic": _critic,
    "vote": _vote,
    "react": _react,
    "tool": _tool,
    "function": _function,
    "memory": _memory,
    "rag": _rag,
    "graphrag": _graphrag,
    "multi_agent": _multi_agent,
    "supervisor": _supervisor,
    "hierarchy": _hierarchy,
    "swarm": _swarm,
    "debate": _debate,
    "tree": _tree,
    "thought_graph": _thought_graph,
    "mcts": _mcts,
    "code": _code,
    "browser": _browser,
    "computer": _computer,
    "research": _research,
    "deep_research": _deep_research,
    "workflow": _workflow,
    "event": _event,
    "human": _human,
    "checkpoint": _checkpoint,
    "heal": _heal,
    "improve": _improve,
    "memory_os": _memory_os,
    "marketplace": _marketplace,
    "simulation": _simulation,
    "agent_os": _agent_os,
}


def render_pattern_readme(pattern: Pattern) -> str:
    use_when = "\n".join(f"- {item}" for item in pattern.use_when)
    notes = "\n".join(f"- {item}" for item in pattern.implementation_notes)
    checks = "\n".join(f"- {item}" for item in pattern.production_checks)
    return f"""# {pattern.id}. {pattern.title}

{pattern.summary}

## Use When

{use_when}

## Minimal Architecture

```mermaid
flowchart LR
    User[User or Event] --> Agent[{pattern.title}]
    Agent --> State[(State)]
    Agent --> Tools[Tools or Models]
    Agent --> Output[Result]
```

## Implementation Notes

{notes}

## Production Checks

{checks}

## Run The Demo

```powershell
agentic-pattern {pattern.folder}
python patterns/{pattern.folder}/demo.py
```

## Extend It

- Swap `MockLLM` for a real model client.
- Add pattern-specific evaluations in `evaluation/`.
- Add tracing fields from `observability/trace-schema.json`.
"""


def render_pattern_demo(pattern: Pattern) -> str:
    return f'''"""Runnable demo for {pattern.title}.

Pattern folder: {pattern.folder}
Summary: {pattern.summary}
Shared implementation: agentic_patterns.patterns.DEMO_RUNNERS["{pattern.demo_kind}"]
"""

from __future__ import annotations

import argparse
from pathlib import Path
import sys


REPO_ROOT = Path(__file__).resolve().parents[2]
SRC_DIR = REPO_ROOT / "src"
if str(SRC_DIR) not in sys.path:
    sys.path.insert(0, str(SRC_DIR))

from agentic_patterns.patterns import find_pattern, run_pattern


PATTERN = "{pattern.folder}"
TITLE = "{pattern.title}"
SUMMARY = {pattern.summary!r}
DEFAULT_TASK = "Show how {pattern.title} helps build reliable agentic systems."


def describe() -> None:
    pattern = find_pattern(PATTERN)
    print(f"{{pattern.id}}. {{pattern.title}}")
    print(pattern.summary)
    print("\\nUse when:")
    for item in pattern.use_when:
        print(f"- {{item}}")
    print("\\nImplementation notes:")
    for item in pattern.implementation_notes:
        print(f"- {{item}}")
    print(f"\\nShared runner: DEMO_RUNNERS[{{pattern.demo_kind!r}}]")


def main() -> None:
    parser = argparse.ArgumentParser(description=SUMMARY)
    parser.add_argument("--task", default=DEFAULT_TASK, help="Task text to feed into this pattern.")
    parser.add_argument("--describe", action="store_true", help="Print pattern notes before running.")
    args = parser.parse_args()

    if args.describe:
        describe()
        print("\\nDemo output:")

    print(run_pattern(PATTERN, task=args.task))


if __name__ == "__main__":
    main()
'''


def write_pattern_scaffold(root: Path) -> None:
    for pattern in PATTERNS:
        directory = root / "patterns" / pattern.folder
        directory.mkdir(parents=True, exist_ok=True)
        (directory / "README.md").write_text(render_pattern_readme(pattern), encoding="utf-8")
        (directory / "demo.py").write_text(render_pattern_demo(pattern), encoding="utf-8")


def _format(pattern: Pattern, values: list[object]) -> str:
    pairs = dict(zip(values[0::2], values[1::2]))
    payload = {"pattern": pattern.folder, **pairs}
    return json.dumps(payload, indent=2, default=str)
