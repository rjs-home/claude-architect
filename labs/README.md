# Labs (low cost)

Each lab is one short script (~1–3 small API calls, a fraction of a cent on Haiku).

## Setup
```bash
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt python-dotenv
cp ../.env.example ../.env   # then add your key
cd 01-structured-output && PYTHONPATH=.. python lab.py
```

## Cost controls
- Default model `claude-haiku-5-5` (override: `LAB_MODEL=...`); `max_tokens` capped.
- Set a monthly spend limit in the Anthropic Console before starting (e.g. $5).
- Keep loops bounded (`MAX_TURNS`). Check usage printed by each lab.
- Verify current model IDs/pricing in the docs; they change.

## Free hands-on (no API spend)
Claude Code config practice for Domain 2: write a `CLAUDE.md`, a custom slash command/skill, a hook in `settings.json`, and an MCP server config in a scratch repo.

| Lab | Concept |
|---|---|
| 01-structured-output | forced tool use, JSON schema, validation |
| 02-agent-loop | tool loop, stop_reason, turn limits |
| 03-caching-and-cost | prompt caching, usage accounting |
