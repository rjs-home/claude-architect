# Tool design & MCP – Q&A

### Q: Why are there example questions in the messages of the server-tool example (web search + code execution)?
**A:** They are the required `user` turn in `messages`. The prompt gives Claude a reason to invoke the tool: a fresh-facts question triggers `web_search`, a calculation triggers `code_execution`. The concept being shown is that these are **server tools**.
**Why / trap:** "Tools differ primarily by where the code runs."
- **Client tools** (user-defined, plus Anthropic-schema tools like `bash`, `text_editor`, `memory`, `computer`) "run in your application." Claude returns `stop_reason: "tool_use"`; your code runs it and sends back a `tool_result`. You must drive the agentic loop.
- **Server tools** (`web_search`, `web_fetch`, `code_execution`, `tool_search`) "run on Anthropic's infrastructure: you see the results directly without handling execution." The response has `server_tool_use` blocks and "you never construct a `tool_result` block for these tools."
- Exceptions where a server tool still needs your attention: (1) **`pause_turn`**: the server-side loop hit its iteration limit; "re-send the conversation (including the paused response)" to continue. Only server tools produce it. (2) Claude calls a server tool in the same parallel group as one of your client tools: the response comes back `tool_use` with a server_tool_use block that has no result yet, and you return the client results to let the API finish it.
- Trap: assuming every tool needs a client-side loop, or that listing a tool forces it to run (the model decides from the prompt unless you set `tool_choice`).
- Not confirmed verbatim: the default `pause_turn` iteration cap (a summary said 10; I haven't confirmed it, so don't memorize a number).
**Confidence:** verified · **Source:** https://platform.claude.com/docs/en/agents-and-tools/tool-use/overview ; https://platform.claude.com/docs/en/agents-and-tools/tool-use/how-tool-use-works ; https://platform.claude.com/docs/en/build-with-claude/handling-stop-reasons
**Tags:** #server-tools #client-tools #tool-use #pause-turn #stop-reason · **Added:** 2026-12-14 · **Verified:** 2026-12-14
**See also:** labs/02-agent-loop

