---
name: swarm
description: Fan out several parallel subagents, collect their results and return one report. Use for /swarm, "swarm this", parallel implementation of independent steps, parallel reviews, or exploring several options at once.
disable-model-invocation: true
---

# Swarm

Run several workers in parallel and turn their results into one report. Workers do the work. The main session talks to the user.

## 1. Frame

1. State what done means and what the report must contain.
2. Choose the shape:
   - Split: each worker takes a different slice, such as one step or one review area.
   - Race: several workers get the same brief. Declare up front how you pick the result: first that passes, best of all, or rank all.
3. Check that the slices are independent. Two workers must never edit the same file. If they would, run those steps one after another.
4. Write each brief so it stands alone. It holds:
   - the goal and why it matters,
   - the exact slice and the files the worker may touch,
   - how to verify the result,
   - the report format below.

## 2. Fan out

Start all workers in one message with the Agent tool. Use `subagent_type: "general-purpose"` for work that edits files and `"Explore"` for read-only work. When workers edit files in parallel, give each one `isolation: "worktree"` and name the branch it starts from.

Subagents do not see the user's output style or this chat. Put everything they need in the brief.

## 3. Collect

Each worker reports one of these, with evidence such as a command, its output, a test name or a file and line:

- `PASS`: done and verified.
- `ISSUES`: every problem it can prove, not only the first.
- `BLOCKED`: what stopped it and what it needs.

Drop a result that has no evidence and start that worker once more. After a second miss, record a gap. A gap is not a pass. If a worker drops out, go on with the others and say so.

For worktrees, review each diff yourself before you merge it into the working branch.

## 4. Report

Write one report in the chat. Give a table with one row per worker: slice, result, evidence. Then list the issues in one line each, and the gaps. Never paste raw worker output.

Hand the report to the ketchup skill (`../ketchup/SKILL.md`) when the user needs a plain summary.

## Long runs

When the context fills up, run the handoff skill (`../handoff/SKILL.md`). The note names each worker, its branch or worktree, and its last result.
