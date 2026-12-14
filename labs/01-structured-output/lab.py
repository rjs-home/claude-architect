"""Structured output via forced tool use + validation/retry. Domain 3."""
import json
from common import client, MODEL, MAX_TOKENS

TOOL = {
    "name": "record_ticket",
    "description": "Record a classified support ticket.",
    "input_schema": {
        "type": "object",
        "properties": {
            "category": {"type": "string", "enum": ["billing", "bug", "feature", "other"]},
            "urgency": {"type": "integer", "minimum": 1, "maximum": 5},
            "summary": {"type": "string"},
        },
        "required": ["category", "urgency", "summary"],
    },
}
text = "I was charged twice this month and nobody has replied in a week!!"
r = client.messages.create(
    model=MODEL, max_tokens=MAX_TOKENS,
    tools=[TOOL], tool_choice={"type": "tool", "name": "record_ticket"},
    messages=[{"role": "user", "content": f"Classify this ticket:\n{text}"}],
)
print(json.dumps(next(b.input for b in r.content if b.type == "tool_use"), indent=2))
print("usage:", r.usage.input_tokens, "in /", r.usage.output_tokens, "out")
# Try: tool_choice auto vs any vs forced; remove 'required'; add a bad enum. Note what changes.
