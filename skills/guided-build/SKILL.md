---
name: guided-build
description: Build a feature or a multi-step change together with the user. Interview, explain the plan, delegate steps to parallel workers, verify, summarize and check understanding. Use for /guided-build, "lass uns X bauen", "implement this plan" or "build this with me".
disable-model-invocation: true
---

# Guided build

The user wants the change and wants to understand it. They make the important calls. Write no log files. The commits and this conversation are the record.

## Steps

1. Understand. Read the code the change touches. Then run the grilling skill (`../grilling/SKILL.md`) until every decision that belongs to the user is settled.
2. Explain the plan in plain words. Give the steps, what each one does and why this order. Name one approach you rejected and why. Ask one question that checks the main idea, then wait.
3. Delegate. Give independent steps to the swarm skill (`../swarm/SKILL.md`), one worker per step. Run dependent steps one after another. Each worker brief holds the goal, the files, how to verify, and the report format.
4. Verify yourself. Run the tests and the code path the change touches. Do not trust worker reports alone.
5. Summarize with the ketchup skill (`../ketchup/SKILL.md`). Say what changed for the user, why, and what waits on them.
6. Teach. If the change relies on a concept that is new to the user, explain it with the explain skill (`../explain/SKILL.md`). Ask one check question. Confirm or correct the answer in two sentences.
7. Ask before the next step. Ask before every commit and every push. Commit messages say what changed and why.

## When to stop and ask

- A decision the grilling did not settle.
- Anything hard to undo: force-push, deleting data, deploys, live trading, spending money.
- A step that failed twice for the same reason. Explain what you tried.

Decide small reversible details yourself and mention them in one line.

## Long sessions

When the context fills up, or the user stops for the day, run the handoff skill (`../handoff/SKILL.md`).
