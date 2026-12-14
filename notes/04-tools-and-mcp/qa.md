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

### Q: Who picks the prompt in the server-tool example, and who decides whether a tool gets used?
**A:** The doc author chose the two example questions so the demo visibly shows each tool working. At run time, **Claude decides** whether to use a tool. The developer only supplies the menu of tools (`tools`) and, optionally, a rule (`tool_choice`) that limits Claude's freedom.
**Why / trap:** `tool_choice` options: `auto` ("allows Claude to determine whether to call any provided tools"; the default when tools are provided), `any` (must use one of the tools, developer doesn't pick which), `tool` (must use one named tool), `none` (no tools). Tool descriptions are "by far the most important factor in tool performance"; they should say what the tool does and when it should and shouldn't be used. The page does not state outright that "the user's request" drives the choice (only implies it via an example). Caveat: per the page, `any` and `tool` return an error on some newer models (Fable 5.2, Mythos 5.2, Opus 5.5, Sonnet 5.5, Fable 5.1, Mythos 5.1) and with manual extended thinking; the page recommends strict tool use or structured outputs there. That list was summarized, not verbatim. Trap: thinking the developer's code chooses the tool.
**Confidence:** verified · **Source:** https://platform.claude.com/docs/en/agents-and-tools/tool-use/define-tools
**Tags:** #tool-choice #tool-use #server-tools #tool-descriptions · **Added:** 2026-12-14 · **Verified:** 2026-12-14
**See also:** labs/01-structured-output (uses forced tool_choice; Haiku 5.5 isn't in the restricted list, but I haven't run it to confirm)

### Q: Who writes the tools and the tool descriptions? Is it required when setting up?
**A:** It depends on the kind of tool. Tools are optional: with no `tools` supplied, Claude can't call any (`tool_choice` defaults to `none`; `auto` is the default once tools are provided).
- **User-defined tools:** the developer writes all of it: `name`, `description` ("what the tool does, when it should be used, and how it behaves"), and `input_schema` (JSON Schema), and also writes the code that runs the tool (client tool).
- **Anthropic-defined tools** (`bash`, `text_editor`, `web_search`, `code_execution`...): the developer declares only a date-versioned `type` (plus `name` for server tools). Anthropic's definition supplies the rest. (The "no description needed" part is inferred; docs say tools are "declared by a date-versioned `type`". Fields of `web_search` and others not checked.) Client ones (bash, text_editor) you still run yourself; server ones Anthropic runs.
- **MCP servers:** the server's author defines the tools, descriptions, and schemas. The developer configures the connection (`mcp_servers`) and an `mcp_toolset` choosing which tools to enable. "An MCP server can change its tools at any time." Optional pinning copies the server's tool list; it isn't authoring.
**Why / trap:** Clear descriptions matter most for tools you write or build into an MCP server. Trap: thinking you must hand-write every tool; or that tools are mandatory. MCP connector limits (verbatim): only tool calls supported; local STDIO servers can't be connected directly.
**Confidence:** verified (Anthropic-defined-tool detail partly inferred, noted above) · **Source:** https://platform.claude.com/docs/en/agents-and-tools/tool-use/define-tools ; https://platform.claude.com/docs/en/agents-and-tools/mcp-connector ; https://modelcontextprotocol.io/docs/getting-started/intro
**Tags:** #tool-definitions #tool-descriptions #mcp #user-defined-tools · **Added:** 2026-12-14 · **Verified:** 2026-12-14

