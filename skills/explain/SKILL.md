---
name: explain
description: Explain how a part of a project works, what a change does, or why it was built this way, so the user understands it. Use for "explain this", "how does X work", "why is it built like this", "what did this change do", "erklär mir das", or before the user changes unfamiliar code.
---

# Explain

The goal is that the user understands. Change nothing.

## Find out

1. Decide the few things the user should walk away with. Choose them from why they ask: they will change it, review it, debug it, or they are new to it. Skip what they already know.
2. How it works. Read the code. For a large area, start one read-only subagent (`subagent_type: "Explore"`) per part and combine what they find.
3. Why it is this way. Read the commits, PR texts and docs that introduced it. Cite what the authors wrote. Mark your own guesses as guesses. Say what the record does not answer.

## Explain

1. Start with a plain definition. Name the thing, say what it is in general, give its common name. Then tie it to this project: "Here, we use it to..."
2. Give the smallest complete answer first, in one or two sentences. Then stop and let the user ask for more.
3. Build the picture step by step. For three or more moving parts, draw a short series of Mermaid diagrams. Each one redraws the last and adds one part.
4. Walk through what happens when the user does the thing, when that makes it click.
5. Define each new term the first time it appears. One sentence in general, one sentence for this case.
6. End with one question that checks the main idea. When the user answers, confirm or correct it in two sentences.

## Style

Write through the unslop skill (`../unslop/SKILL.md`). Explain it like you would to a colleague, out loud. Use the user's language. Lists of functions and constants are reference, not teaching. Leave them out unless asked.
