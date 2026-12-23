---
name: to-spec
description: Turn the current conversation into a spec and publish it as a GitHub issue or a local file. It writes down what was already settled and asks only about decisions that are still open. Use for /to-spec, "write the spec", "make a spec from this", or after a grilling session about a feature.
disable-model-invocation: true
argument-hint: "Which feature should the spec cover?"
---

# To spec

Turn what this conversation already settled into a spec. Do not interview the user again. Write down what you know.

## Where the spec goes

Run `git remote -v` and `gh auth status`. If a remote points to GitHub and `gh` works, the spec becomes a GitHub issue with the label `spec`. Otherwise it goes to `.scratch/<feature>/spec.md`, where `<feature>` is a short slug. Tell the user which one you chose. The to-tickets skill uses the same place.

## Steps

1. Read the code the feature touches, if you have not yet. Use the project's own terms. Follow the decision records in that area, if the project keeps them.
2. List the open decisions. A decision is open when the conversation did not settle it and the code does not answer it. If any are open, run the grilling skill (`../grilling/SKILL.md`) on those decisions only.
3. Pick the test seams. A seam is the place where a test calls the code and checks the result. Prefer seams that exist. Pick the highest seam that still sees the behavior. Fewer seams are better, and one is ideal. Show the seams to the user and wait for their yes.
4. Write the spec with the template below.
5. Show the spec in the chat. Ask before you create a GitHub issue. Then publish it, create the `spec` label if it is missing, and give the link or the path.

Then suggest the next step: the to-tickets skill (`../to-tickets/SKILL.md`).

## Template

```markdown
## Problem

The problem from the user's point of view.

## Solution

The solution from the user's point of view.

## User stories

A long numbered list that covers every part of the feature. Each story has this form:

1. As a <actor>, I want <feature>, so that <benefit>.

## Implementation decisions

The modules to build or change, their interfaces, schema changes, API contracts,
architecture decisions and specific interactions.

## Testing decisions

What makes a good test here: it checks behavior from outside, not implementation details.
Which modules get tests, and at which seams. Similar tests in the codebase to copy from.

## Out of scope

What this spec does not cover.

## Further notes

Anything else the next agent needs.
```

Leave file paths and code out of the spec. They go stale fast. One exception is a snippet from a prototype that states a decision more precisely than prose, such as a state machine, a schema or a type. Keep only the part that holds the decision, and mark it as coming from a prototype.
