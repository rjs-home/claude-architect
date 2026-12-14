# claude-architect

Study notebook for the Claude Certified Architect – Foundations exam.

- `notes/` – Q&A by topic area (one folder per domain; each has `README.md` summary + `qa.md`)
- `notes/missed.md` – practice questions I got wrong, and why
- `labs/` – low-cost hands-on exercises
- `scripts/index.py` – rebuilds `INDEX.md` (tag/topic index) from all Q&A
- `exam-guide.md` – paste the official exam outline here (not yet added)

## Workflow
Ask Claude a question in a session -> it answers and files it under the right domain. Run `python scripts/index.py` to refresh the index.

## Domains (provisional; confirm against the official guide)
| # | Folder | Approx. weight |
|---|---|---|
| 1 | 01-agentic-architecture | ~27% |
| 2 | 02-claude-code | ~20% |
| 3 | 03-prompting-structured-output | ~20% |
| 4 | 04-tools-and-mcp | ? (guess) |
| 5 | 05-context-and-reliability | ? (guess) |
