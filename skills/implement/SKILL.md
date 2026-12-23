---
name: implement
description: Implement one ticket, or a whole spec with its tickets, test first. For a whole spec it runs every ready ticket in parallel worktrees through swarm, merges them into one integration branch and reviews the result with code-review. Asks before every commit and merge. Use for /implement, "implement this ticket", "build the spec", or after to-tickets.
disable-model-invocation: true
argument-hint: "Ticket or spec: issue number, link or path"
---

# Implement

Build what a ticket or a spec describes. Tests come first. The user approves every commit and every merge.

## Start

Fetch what the user passed. For an issue, run `gh issue view <number> --comments`. For a file, read it. Read the spec the ticket belongs to. State the title before you start. If the reference is unclear, ask.

For one ticket, follow "One ticket". For a spec with several tickets, follow "Whole spec".

## Test first

For each behavior in the ticket:

1. Write a test at the seam the spec agreed on. Run it and watch it fail for the reason you expect.
2. Write the least code that makes it pass.
3. Run the test again. Clean up the code while it stays green.

Tests check behavior through the public interface, not implementation details. Run the type check and the single test file often. Run the full test suite once at the end.

## One ticket

1. Build the ticket with the test-first loop.
2. Run the full test suite and the type check.
3. Run the code-review skill (`../code-review/SKILL.md`) on the change. Fix the findings the user picks.
4. Say what changed and why, in plain words. Ask before you commit. The commit message names the ticket.
5. Ask before you close the issue. For a local ticket, set its status to done.

## Whole spec

The tickets form a graph. The frontier is every open ticket whose blockers are done.

1. Read the spec and every ticket. Work out the graph and the first frontier.
2. If the tickets need research first, start one worker for it. It saves its notes as markdown in the temp folder, outside the repo, so every later worker can read them.
3. Create the integration branch `spec/<feature>` from the main branch. Tell the user its name.
4. Send the frontier to the swarm skill (`../swarm/SKILL.md`). Each ticket gets one worker in its own worktree, on its own branch, started from the integration branch. Each brief points to the spec, the ticket and the notes instead of copying them. Copy the test-first loop into each brief, because workers do not see this file. Each worker commits on its own branch and merges the tip of the integration branch into it before it reports.
5. Review each worker's diff yourself. Merge it into the integration branch and run the full test suite.
6. When a merge frees new tickets, start workers for them.
7. When all tickets are done, run the code-review skill on the integration branch against the main branch. One fresh worker fixes the findings the user picks.
8. Summarize with the ketchup skill (`../ketchup/SKILL.md`). Ask before you merge the integration branch into the main branch, push, open a pull request or close tickets.
9. Remove the worktrees.

## When to stop and ask

- A ticket contradicts the spec, or needs a decision the spec left open.
- A test fails twice for the same reason. Explain what you tried.
- Anything hard to undo: force-push, deleting data, deploys, spending money.

Decide small reversible details yourself and mention them in one line.

## Long sessions

When the context fills up, or the user stops for the day, run the handoff skill (`../handoff/SKILL.md`). The note names the spec, the integration branch, the done tickets and the current frontier.
