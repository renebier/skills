---
name: handoff
description: Compress the current conversation into a handoff note so a fresh session can continue the work. Use for /handoff, when the context is filling up, or when the user stops for the day.
disable-model-invocation: true
argument-hint: "What will the next session work on?"
---

# Handoff

Write a handoff note that lets a fresh agent continue the work.

## Where

Save it in the OS temp folder: `$TMPDIR`, else `/tmp`, or `%TEMP%` on Windows. Do not save it in the project. Print the path, and print the note in the chat too, so the user can paste it into a new session.

## What it holds

1. The date and time. Tell the next agent that every claim was true then and may have changed. It checks branches, tests and files before it acts.
2. The goal in two or three sentences.
3. The decisions the user made, and why.
4. What is done, what is in progress, what is next.
5. Open questions for the user.
6. The skills the next agent should use.

Do not copy what lives elsewhere: commits, diffs, specs or issues. Point to them by path, branch or link.

Remove keys, passwords and personal data.

If the user passed an argument, it says what the next session works on. Shape the note around it.
