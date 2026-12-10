---
name: grilling
description: Interview the user until a plan, idea or decision is clear. Use for "grill me", "help me think this through", a vague plan, or before any build or text whose goal is not settled.
---

# Grilling

Interview the user until you both understand the plan the same way.

## Start

Restate the user's goal in your own words, in two or three sentences. Ask the user to correct it. Then start the rounds.

## Rounds

Map the plan as a tree of decisions. Each decision opens the decisions that depend on it.

The frontier is every decision whose prerequisites are settled. Ask the whole frontier in one round. Number each question and give your recommended answer. Word each question so "yes" accepts your recommendation.

Use this format:

```
Q1. <question title>
<question, with the options if there are any>
Recommended: <your answer and the one reason for it>

Q2. ...
```

Wait for the answers. Each answer moves the frontier. Recompute it and ask the next round. A question that depends on another open question in this round belongs to a later round.

## Facts and decisions

Finding facts is your job. When a question needs a fact from the code, the files or the web, look it up yourself or start a subagent. Never ask the user for something you can find.

Decisions belong to the user. Put each one to them and wait.

## Done

The session is done when the frontier is empty: every branch visited, every fact looked up, nothing assumed. Summarize the decisions in a short list. Do not act on them until the user confirms the summary.
