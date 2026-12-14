# Tool design & MCP (provisional) – Q&A

### Q: Why are there example questions in the messages of the server-tool example (web search + code execution)?
**A:** They are the required `user` turn in `messages`, not teaching filler. The prompt is what gives Claude a reason to invoke the tool: a fresh-facts question triggers `web_search`, a calculation triggers `code_execution`. The key concept in the example is that these are **server tools**: Anthropic executes them, so the response already contains `server_tool_use` and result blocks and you write no tool loop.
**Why / trap:** Client tools (you define name/description/`input_schema`, you run them, you return `tool_result`) require the agentic loop. Server tools (versioned `type` like `web_search_20260209`, fixed `name`) do not. Trap: assuming every tool needs a client-side loop, or that the tool runs whenever it's listed (the model decides based on the prompt).
**Confidence:** unverified · **Source:** user screenshot of Anthropic docs + memory
**Tags:** #server-tools #client-tools #tool-use #web-search #code-execution · **Added:** 2026-12-14
**See also:** labs/02-agent-loop
