# Workflows

Seven workflows cover most work. Each section says when to use it, what to type and what happens.

## Build a feature or change

Use it for any change with more than one step. Type `/guided-build` and describe the change.

```mermaid
flowchart TD
  A[You describe the change] --> B[grilling: numbered questions with recommendations]
  B --> C[Claude explains the plan and asks one check question]
  C --> D{Steps independent?}
  D -->|yes| E[swarm: one worker per step, in parallel]
  D -->|no| F[one step after another]
  E --> G[Claude runs the tests itself]
  F --> G
  G --> H[ketchup: what changed, why, what waits on you]
  H --> I[explain: the new concept, one check question]
  I --> J[You approve the commit and the next step]
  J --> C
```

What you get:

- You make every decision that matters. Claude decides small reversible details and tells you.
- Workers run in parallel. You read one summary, not their output.
- No progress files. The chat and the commits are the record.
- Claude asks before every commit and push.

## Spec to code

Use it for a feature too big for one session, or one you want built by parallel workers. `guided-build` stays the choice for a change you can finish in one session.

```mermaid
flowchart LR
  A[grilling: your decisions] --> B[/to-spec/]
  B --> C[/to-tickets/]
  C --> D[/implement/]
  D --> E[code-review]
  E --> F[You approve the merge]
```

1. Talk the feature through, or run `/grilling`.
2. `/to-spec` writes down what you settled. It asks only about open decisions and the test seams.
3. `/to-tickets` breaks the spec into thin tickets, each with the tickets that block it. You approve the list.
4. `/implement` with one ticket builds it here. With the spec, it sends every ready ticket to `swarm`, one worktree each, and merges the results into one integration branch.

Specs and tickets become GitHub issues when the repo has a GitHub remote and `gh` works. Otherwise they go to `.scratch/<feature>/`. Claude asks before it creates issues, commits or merges.

## Put an idea into words

Use it for READMEs, thesis paragraphs, emails or project pitches. Say "help me word this" or type `/idea-to-words`.

1. Claude asks who reads the text and in which language.
2. It asks one question at a time and restates your idea every few answers.
3. It offers two or three wordings. You pick or mix.
4. `unslop` polishes the result.

For a long text, such as a thesis chapter, use two steps:

```mermaid
flowchart LR
  A[/writing-fragments/] -->|raw file| B[/writing-shape/]
  B --> C[unslop pass]
```

`writing-fragments` interviews you and appends fragments to a file. `writing-shape` builds the text from that file, one block at a time.

If your idea feels vague, run `/reframe` first. It teaches the expert terms for what you are building.

## Understand code or a change

- Ask "how does X work?" or "why is it built like this?". `explain` starts on its own.
- When an answer does not land, type `/wait-what`.
- After a long run or a break, type `/ketchup`.

`explain` gives the short answer first, draws diagrams that build up step by step, and ends with one check question.

## Review before a merge or release

```mermaid
flowchart LR
  A[code-review] --> B{ML, statistics or backtest results?}
  B -->|yes| C[science-review]
  B -->|no| D[You pick the fixes]
  C --> D
  D --> E[Fixes with a failing test first]
```

- `code-review` checks the code: bugs, missing requirements, standards, security and tests. Each finding needs a run or a cited rule.
- `science-review` checks the results: leakage, split design, baselines, uncertainty, backtest bias, and whether the text claims more than the evidence. It ignores code style.

Both explain the worst finding and ask before they fix anything.

## Study a topic

Type `/study` in an empty folder for the topic, for example `~/study/ml-exam`. The first session asks why you learn it and, for an exam, the date and format. Each session gives one short lesson and practice questions. Learning records in the folder decide what comes next.

## Long sessions and coming back

- When a session gets long, type `/handoff`. Paste the note into a new session.
- When you come back after a break, type `/ketchup` in the same session.

### Handoff or /compact

Claude Code compacts on its own when the context window is nearly full. It replaces the older messages with a summary and the session goes on. `/compact` does the same on demand and takes instructions, for example `/compact keep the decisions about the save system`.

| | `/compact` or auto compaction | `/handoff` |
| --- | --- | --- |
| Session | Stays the same | You start a new one and paste the note |
| What it keeps | A summary of everything | The goal, your decisions, next steps and open questions |
| Dead ends and old tool output | Some of it stays in the summary | Left out |
| Old facts | Not marked | The note tells the next agent to check branches, tests and files first |

Use `/compact` in the middle of one task. Use `/handoff` at a natural break: you switch tasks, you stop for the day, or the session holds many failed attempts.

## How the skills call each other

```mermaid
flowchart TD
  GB[guided-build] --> GR[grilling]
  GB --> SW[swarm]
  GB --> KE[ketchup]
  GB --> EX[explain]
  GB --> HO[handoff]
  TS[to-spec] --> GR
  TS --> TT[to-tickets]
  TT --> GR
  TT --> IM[implement]
  IM --> SW
  IM --> CR
  IM --> KE
  IM --> HO
  CR[code-review] --> SW
  CR --> EX
  SR[science-review] --> SW
  SR --> CR
  IW[idea-to-words] --> UN[unslop]
  IW --> WF[writing-fragments]
  WF -.-> WS[writing-shape]
  WS --> UN
```

A skill calls another by reading its file at `../<name>/SKILL.md`. This works for slash-only skills too. Install the whole suite so every link resolves.
