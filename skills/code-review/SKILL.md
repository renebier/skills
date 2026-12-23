---
name: code-review
description: Review code changes with parallel reviewers for bugs, missed requirements, broken standards, security and tests. Only findings proven by a run or a cited rule survive. Explains each finding and lets the user pick what to fix. Use for "review", "code review", "full in depth code review", "post review", "finales code review", or before a merge or release. For the validity of ML, statistics or backtest results use science-review.
---

# Code review

Find what is wrong with a change, prove it, explain it, and let the user decide what gets fixed. A finding without evidence does not reach the user.

## 1. Pin the scope

Use the fixed point the user names: a commit, branch, tag or `main`. Without one, use the merge base with the default branch.

- Diff: `git diff --merge-base <ref>` plus untracked files from `git ls-files --others --exclude-standard`.
- Commits: `git log <ref>..HEAD --oneline`.

Check that the ref resolves and the diff is not empty before you go on.

## 2. Collect context

- Intent. Read the user's request, the commit messages, the PR text and any plan in the chat. State the intent in one or two sentences. Ask the user when it is unclear.
- Standards. Find every file that says how code should be written: `AGENTS.md`, `CLAUDE.md`, `CONTRIBUTING.md`, `CODING_STANDARDS.md`, linter and formatter configs.
- Checks. Find the test, lint and type commands in `package.json`, `pyproject.toml`, `Makefile` or the CI config. Run them once. A failing check is already a finding.

## 3. Review in parallel

Run the swarm skill (`../swarm/SKILL.md`) with read-only reviewers (`subagent_type: "Explore"`). Diffs under 150 lines get two reviewers: correctness with tests, and the rest. Larger diffs get one reviewer per area:

- Correctness. Logic errors and edge cases: empty input, zero, None, boundaries, rounding, money in floats, time zones, error paths, concurrency, leaked resources.
- Spec. What the intent asked for that is missing or partial. Behavior nobody asked for. Parts that look done but act wrong. Quote the intent line.
- Standards and design. Breaches of the documented standards, cited by file and rule. Then the smell list below, always labeled as a judgment call. A documented standard overrides the smell list.
- Security and config. Secrets in code or logs, injection, unsafe defaults such as default passwords, open ports or debug mode, missing input checks at system boundaries, unpinned dependencies.
- Tests. Changed behavior with no test. Tests that check internals instead of behavior. Tests that cannot fail: break the code on purpose and see whether the test notices.

Each brief holds the diff commands, the commit list, the intent, the standards files and the area. It ends with this:

> Report each finding with a title, file and line, a severity, the evidence and a suggested fix. Evidence is a command with its output, a failing test, or a quoted rule. Say what goes wrong for a user. Put repro scripts in a temp folder, never in the repo. Leave out anything you did not show. No findings is a valid result. Stay under 400 words.

## 4. Verify

Rerun every command a finding cites. Keep the finding when the output shows the failure and the failure breaks the intent. For a standards finding, check that the cited rule exists. Merge findings with the same root cause. Count what you dropped per reviewer.

## 5. Report

1. The intent, in one sentence.
2. The check results.
3. Findings by severity. Label each with its area, so style findings never bury a bug.
   - High: wrong results, data loss, a security hole, or a crash on normal input.
   - Medium: wrong in edge cases, or changed logic without a test.
   - Low: judgment calls, naming, smells.
4. For each finding: what goes wrong for a user, why the code does it, the evidence and the fix.
5. The dropped count per reviewer, with the main reason.

Then explain the idea behind the worst finding, so the user can spot it next time. Use the explain skill (`../explain/SKILL.md`) if it is a new concept. Ask one check question.

## 6. Fix what the user picks

Ask which findings to fix. Recommend all High findings and the cheap Medium ones. Fix each with a test that fails before the fix and passes after. Run all checks again. Report what changed. Commit only when the user says so.

## Smell list

Each line names the smell, then the usual fix.

- Unclear name. Rename it. If no honest name comes, the design is unclear.
- Duplicated logic in several hunks or files. Extract it once.
- A function that uses another object's data more than its own. Move it to that data.
- The same few values always passed together. Bundle them in one type.
- A string or number that stands for a domain concept. Give the concept a small type.
- The same switch on the same type in several places. Use one map or polymorphism.
- One change that needs edits in many files. Gather what changes together.
- One module edited for several unrelated reasons. Split it.
- Abstractions or options for needs nobody has. Delete them.
- Long call chains the caller should not know about. Hide them behind one method.
- A layer that only passes calls on. Remove it.

## Long reviews

When the context fills up before the fixes are done, run the handoff skill (`../handoff/SKILL.md`). The note lists the findings the user picked and which of them are fixed.
