# Study repo: Claude Certified Architect – Foundations

This repo is a personal study notebook. The user asks clarifying questions; you answer AND file the Q&A.

## Filing rules
1. After answering a study question, append it to the best-fit `notes/<domain>/qa.md` using the template below. Don't wait to be asked.
2. If it fits no domain, use `notes/_unsorted.md`. If it spans domains, file under the primary one and add `See also:` links.
3. Keep answers short and exam-oriented: what the right answer is, why, and the tempting wrong answer.
4. Verify before filing. Check every factual claim against official Anthropic docs (docs.claude.com / platform.claude.com / anthropic.com/engineering) and record the URL as the source. Quote key wording. If part of a claim can't be confirmed, say exactly which part in the entry and the answer, rather than labeling the whole thing unverified. Don't state unchecked claims as fact. Use the `web-fetch` agent for research; its reports can be partly summarized, so note when a quote isn't verbatim.
5. Mistakes on practice questions go in `notes/missed.md` with the reason they were missed.
6. Domain list/weights are PROVISIONAL until `exam-guide.md` (official outline) is added. Re-sort when it is.
7. The exam content is confidential: never store recalled real exam questions. Original practice questions only.

## Q&A template
```
### Q: <question>
**A:** <answer>
**Why / trap:** <reasoning, common wrong answer>
**Confidence:** verified · **Source:** <official doc URL(s)>
**Tags:** #tag #tag  · **Added:** YYYY-MM-DD · **Verified:** YYYY-MM-DD
```

## Labs
`labs/` holds cheap hands-on exercises (Python, Anthropic SDK, Haiku model). See labs/README.md for cost controls. Never commit API keys.
