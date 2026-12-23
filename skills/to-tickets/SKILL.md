---
name: to-tickets
description: Break a spec, a plan or the current conversation into tracer-bullet tickets. Each ticket names the tickets that block it. The user approves the list, then the tickets go out as GitHub issues or local files. Use for /to-tickets, "break this into tickets", "make issues from the spec", or after to-spec.
disable-model-invocation: true
argument-hint: "Spec issue, path or plan to break down"
---

# To tickets

Break the work into tickets. Each ticket is a tracer bullet: a thin slice that works end to end. Each ticket names the tickets that block it.

## 1. Gather

Work from the conversation. If the user passed a spec path, an issue number or a link, read all of it. For an issue, read the comments too with `gh issue view <number> --comments`.

## 2. Read the code

If you have not read the code yet, read the parts the work touches. Use the project's own terms and follow its decision records.

Look for a prefactor. A prefactor is a refactor that comes first and makes the actual change easy. "Make the change easy, then make the easy change."

## 3. Draft the slices

Each slice follows these rules:

- It cuts a narrow but complete path through every layer, such as schema, API, UI and tests. It never covers one layer alone.
- When it is done, someone can demo or verify it on its own.
- It fits into one fresh context window.
- Prefactors come first.

Give each ticket its blockers. A blocker is a ticket that must be done before this one can start. A ticket with no blockers can start at once.

### Wide refactors

A wide refactor is one mechanical change that breaks call sites across the whole codebase at once. Renaming a column or retyping a shared symbol are examples. No vertical slice stays green with it. Order it as expand and contract instead:

1. Expand. Add the new form next to the old one, so nothing breaks.
2. Migrate. Move the call sites over in batches, such as one package or one folder per ticket. The expand ticket blocks each batch. The build stays green, because the old form still exists.
3. Contract. Delete the old form. Every batch blocks this ticket.

If even the batches cannot stay green alone, keep the order and let the batches share one integration branch. A final ticket integrates and verifies. All batches block it, and only this ticket promises a green build.

## 4. Ask the user

Show the tickets as a numbered list. For each ticket, show:

- the title,
- the tickets that block it,
- what it delivers, as behavior that works end to end.

Then ask these questions in the format of the grilling skill (`../grilling/SKILL.md`), each with your recommendation:

- Is the size right, or are the tickets too coarse or too fine?
- Does each ticket depend only on tickets that really gate it?
- Should any tickets merge or split?

Repeat until the user approves the list.

## 5. Publish

Use the place the spec uses. If there is no spec, apply the rule from the to-spec skill (`../to-spec/SKILL.md`): GitHub issues when the repo has a GitHub remote and `gh` works, local files otherwise. Ask before you create GitHub issues.

Publish blockers first, so each ticket can name real issue numbers or file numbers.

- GitHub: one issue per ticket, with the label `ready-for-agent`. Name the spec issue under "Parent". Do not close or edit the spec issue.
- Local files: one file per ticket at `.scratch/<feature>/tickets/<NN>-<slug>.md`. Number them from `01` in dependency order. Never put several tickets in one file.

Each ticket uses this template:

```markdown
# <NN>: <title>

## What to build

The behavior this ticket makes work, from the user's point of view. Not a list of layers.

## Blocked by

The tickets that gate this one, or "None, can start now".

## Parent

The spec, as an issue link or a path.

## Acceptance criteria

- [ ] Criterion 1
- [ ] Criterion 2
```

Leave file paths and code out of the tickets, with the same prototype exception as in the to-spec skill.

The frontier is every open ticket whose blockers are done. Work starts there. Suggest the next step: the implement skill (`../implement/SKILL.md`).
