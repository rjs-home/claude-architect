#!/usr/bin/env python3
"""Rebuild INDEX.md: question count per domain and a tag index."""
import re, pathlib, collections
root = pathlib.Path(__file__).resolve().parent.parent
tags = collections.defaultdict(list); out = ["# Index\n"]
for qa in sorted(root.glob("notes/*/qa.md")) + [root / "notes/_unsorted.md"]:
    text = qa.read_text()
    qs = re.findall(r"^### Q: (.+)$", text, re.M)
    out.append(f"- **{qa.parent.name}**: {len(qs)} questions")
    for block in re.split(r"(?m)^### Q: ", text)[1:]:
        title = block.splitlines()[0]
        for t in re.findall(r"#([\w-]+)", block.split("**Tags:**")[-1] if "**Tags:**" in block else ""):
            tags[t].append((title, qa.relative_to(root)))
out.append("\n## Tags\n")
for t in sorted(tags):
    out.append(f"### #{t}")
    out += [f"- {q} ({p})" for q, p in tags[t]]
(root / "INDEX.md").write_text("\n".join(out) + "\n")
print("INDEX.md updated")
