# Agentic architecture & orchestration – Q&A

### Q: What's the difference between an agentic loop and a multi-agent orchestrator?
**A:** An agentic loop is a *single* agent's control cycle: call the model, run any tools it requests, feed the results back, and repeat until `stop_reason` is `end_turn` (or a turn limit hits). A multi-agent orchestrator is a *layer above* that: one coordinating agent (or code) decomposes a task, delegates pieces to subagents (each running its own agentic loop), then collects and synthesizes their results.
**Why / trap:** The loop is about *iteration* (model decides next tool call); orchestration is about *delegation* (who does which subtask). Orchestrators contain loops, not the reverse. Trap: assuming multi-agent is always better. It adds cost, latency, and coordination failure modes; use it when subtasks are parallelizable, need isolated context, or need different tools/permissions. Otherwise a single loop with good tools wins. Subagents only see what the orchestrator passes them, so context handoff is the main design problem.
**Confidence:** unverified · **Source:** memory (check Anthropic docs on agents/subagents)
**Tags:** #agentic-loop #orchestration #subagents #stop-reason · **Added:** 2026-12-14
