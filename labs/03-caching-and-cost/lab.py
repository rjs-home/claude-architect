"""Prompt caching: compare usage on repeated calls with a long shared prefix. Domain 5."""
from common import client, MODEL
# Caching needs a minimum prefix length (model-dependent; check docs). Pad to be safely above it.
long_doc = "Reference material about widgets. " * 600
for i in range(2):
    r = client.messages.create(
        model=MODEL, max_tokens=50,
        system=[{"type": "text", "text": long_doc, "cache_control": {"type": "ephemeral"}}],
        messages=[{"role": "user", "content": "Say 'ok'."}],
    )
    u = r.usage
    print(f"call {i}: input={u.input_tokens} cache_write={u.cache_creation_input_tokens} cache_read={u.cache_read_input_tokens}")
# Expect: call 0 writes cache, call 1 reads it. Try changing one early character and re-run.
