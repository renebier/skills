# Skill reference

Each section says how a skill starts, what it does, what it writes and where it comes from. "Auto" means Claude starts it when your request matches its description.

## Think and write

### grilling

- Starts: auto, or `/grilling`
- Writes: Nothing. It ends with a short list of the decisions.
- Source: Matt Pocock, `grilling`

Interviews you until a plan, idea or decision is clear. It restates your goal, then asks every open decision in numbered rounds. Each question has a recommended answer, worded so that "yes" accepts it. It looks up facts itself and never asks you for them.

### idea-to-words

- Starts: auto, or `/idea-to-words`
- Writes: Nothing, unless you ask it to save the text.
- Source: New

Turns an idea into text you would sign. It asks one question at a time, restates the idea, keeps your good phrases, offers two or three wordings and polishes the one you pick.

### writing-fragments

- Starts: `/writing-fragments`
- Writes: Appends to the file you name.
- Source: Matt Pocock, `writing-fragments`

Interviews you about a long text and appends every useful fragment to one markdown file. No structure yet. It pushes for a leading word that names the whole idea.

### writing-shape

- Starts: `/writing-shape`
- Writes: Writes a new text file. Never edits the raw file.
- Source: Matt Pocock, `writing-shape`

Builds a finished text from a raw file. You pick an opening, then the text grows one block at a time. It tracks which concepts the reader already knows.

### reframe

- Starts: `/reframe`
- Writes: Nothing.
- Source: pstack, `reframe`

Teaches 8 to 12 expert terms for what you build, with real examples and links. It borrows terms from neighboring fields and rewrites your description with them.

### unslop

- Starts: auto, or `/unslop`
- Writes: Edits the text you point it at.
- Source: pstack, `unslop`

Removes AI tells from text, with numbered rules. Rules 40 to 44 cover German. Other skills and the output style use it for every text they write.

## Build

### guided-build

- Starts: `/guided-build`
- Writes: Code changes and commits after your approval. No log files.
- Source: New

Builds a change together with you. It runs grilling, explains the plan, sends independent steps to swarm, runs the tests itself, summarizes with ketchup, teaches the new concept and asks before every commit.

### swarm

- Starts: `/swarm`, or from other skills
- Writes: Whatever the workers' briefs allow.
- Source: pstack, `swarm`

Starts several subagents in parallel. Each gets a standalone brief and reports PASS, ISSUES or BLOCKED with evidence. Results without evidence get one retry. You get one table, never raw output. Workers that edit files run in separate git worktrees.

### to-spec

- Starts: `/to-spec`
- Writes: A GitHub issue with the label `spec` after your approval, or `.scratch/<feature>/spec.md`.
- Source: Matt Pocock, `to-spec`

Writes down what the conversation settled as a spec: problem, solution, user stories, implementation and testing decisions, and what is out of scope. It does not interview you again. It runs grilling only on decisions that are still open, and it asks you to confirm the test seams.

### to-tickets

- Starts: `/to-tickets`
- Writes: GitHub issues with the label `ready-for-agent` after your approval, or one file per ticket in `.scratch/<feature>/tickets/`.
- Source: Matt Pocock, `to-tickets`

Breaks a spec or plan into tracer-bullet tickets. Each ticket is a thin slice through every layer that can be verified on its own, and each names the tickets that block it. Wide refactors get an expand, migrate and contract order. You approve the list before anything is published.

### implement

- Starts: `/implement`
- Writes: Code and tests. Commits after your approval. For a whole spec, one integration branch and temporary worktrees.
- Source: Matt Pocock, `implement` and `implement-spec`, merged

Builds one ticket, or every ticket of a spec, test first. For a spec, it sends each ready ticket to swarm in its own worktree, merges the results into one integration branch and starts the tickets that become ready. It ends with code-review and asks before every commit, merge, push and closed issue.

## Understand and learn

### explain

- Starts: auto, or `/explain`
- Writes: Nothing. It changes no code.
- Source: pstack, `teach`, `how` and `why`

Explains how code works, what a change does, or why it was built this way. It gives the short answer first, builds diagrams step by step, defines new terms and ends with one check question. The why part cites commits and PR texts.

### wait-what

- Starts: `/wait-what`
- Writes: Nothing.
- Source: Matt Pocock, `wait-what`, and pstack, `bro`

Says the last message again: the missing context, the point in plain words, one example from your project, shorter than before.

### study

- Starts: `/study`
- Writes: `MISSION.md`, `RESOURCES.md`, `NOTES.md`, `lessons/`, `reference/`, `learning-records/` in the current folder.
- Source: Matt Pocock, `teach`

Teaches a topic over several sessions. It keeps a mission, trusted resources, short lessons and learning records in the current folder. Lessons use recall, spacing and instant feedback.

## Review

### code-review

- Starts: auto, or `/code-review`
- Writes: Fixes only what you pick, each with a test that fails first.
- Source: Matt Pocock, `code-review`, with the proof rule from pstack, `interrogate`

Reviews a diff with parallel reviewers for correctness, spec, standards, security and tests. Every finding needs a command with its output, a failing test or a cited rule. Claude reruns each one before you see it. You get findings by severity, an explanation of the worst one, and the choice of what to fix.

### science-review

- Starts: auto, or `/science-review`
- Writes: Probes run on copies. Fixes only what you pick, with old and new numbers side by side.
- Source: New

Checks whether results hold. It lists the claims, asks your prediction, maps the pipeline, works through a checklist on data, leakage, evaluation, statistics, backtests and wording, and probes each suspicion with a run. Each claim gets HOLDS, WEAKENED, FAILS or UNTESTED. It ignores code style.

## Sessions

### ketchup

- Starts: `/ketchup`, or from other skills
- Writes: Nothing. Read-only.
- Source: pstack, `ketchup`

Catches you up on what changed since your last message, in under 100 words, then lists every decision waiting on you with a recommendation, evidence and risk.

### handoff

- Starts: `/handoff`
- Writes: One file in the temp folder, also printed in the chat.
- Source: Matt Pocock, `handoff`

Writes a dated note with the goal, your decisions, the state of the work, open questions and the skills to use next. A fresh session continues from it.

## Output style

### explain-and-ask

- Starts: `/output-style explain-and-ask`, or as the default in `~/.claude/settings.json`
- Source: new

Shapes every reply of the main session. Before a change, Claude says what and why, names one rejected option and asks your decisions with a recommendation. After a change, it summarizes in plain words and asks one check question. It replies in your language and writes no progress files. Subagents do not see it, so the main session writes all summaries.
