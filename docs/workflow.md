# Workflows

Six workflows cover most work. Each section says when to use it, what to type and what happens.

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

## How the skills call each other

```mermaid
flowchart TD
  GB[guided-build] --> GR[grilling]
  GB --> SW[swarm]
  GB --> KE[ketchup]
  GB --> EX[explain]
  GB --> HO[handoff]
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
