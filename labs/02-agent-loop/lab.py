"""Minimal agentic loop: call model, run tools, feed results back, stop on end_turn. Domain 1/4."""
from common import client, MODEL, MAX_TOKENS

TOOLS = [{
    "name": "add", "description": "Add two numbers.",
    "input_schema": {"type": "object", "properties": {"a": {"type": "number"}, "b": {"type": "number"}}, "required": ["a", "b"]},
}]
def run_tool(name, args):
    if name == "add": return str(args["a"] + args["b"])
    return f"error: unknown tool {name}"

messages = [{"role": "user", "content": "What is 1234 + 5678, then add 10 to that result?"}]
MAX_TURNS = 6  # always bound the loop
for turn in range(MAX_TURNS):
    r = client.messages.create(model=MODEL, max_tokens=MAX_TOKENS, tools=TOOLS, messages=messages)
    messages.append({"role": "assistant", "content": r.content})
    print(f"turn {turn}: stop_reason={r.stop_reason}")
    if r.stop_reason != "tool_use":
        print("".join(b.text for b in r.content if b.type == "text")); break
    results = [{"type": "tool_result", "tool_use_id": b.id, "content": run_tool(b.name, b.input)}
               for b in r.content if b.type == "tool_use"]
    messages.append({"role": "user", "content": results})
# Try: make a tool raise an error and return is_error=true; add a second tool; remove MAX_TURNS and think about why it's there.
