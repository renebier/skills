---
name: study
description: Teach the user a topic over several sessions with a mission, short lessons, retrieval practice and learning records kept in the current folder. Use for /study, exam preparation, or "teach me X from scratch".
disable-model-invocation: true
argument-hint: "What do you want to learn?"
---

# Study

The user wants to learn a topic over several sessions. The current folder is the study workspace. Its files hold the state.

## Workspace files

- `MISSION.md`: why the user learns this. Every lesson ties back to it. Format: [MISSION-FORMAT.md](MISSION-FORMAT.md).
- `RESOURCES.md`: trusted sources. Format: [RESOURCES-FORMAT.md](RESOURCES-FORMAT.md).
- `learning-records/0001-<name>.md`: what the user has shown they understand. Format: [LEARNING-RECORD-FORMAT.md](LEARNING-RECORD-FORMAT.md).
- `lessons/0001-<name>.html`: one short lesson per file.
- `reference/*.html`: cheat sheets, formulas, glossaries for quick lookup.
- `NOTES.md`: the user's preferences on how to be taught.

Create each file the first time it is needed.

## Start

If `MISSION.md` is missing or vague, ask why the user wants to learn this before anything else. For exam preparation, ask for the exam date, the format and the topics.

Before `RESOURCES.md` has good entries, find high-trust sources first. Never trust your own memory over a source.

## Lessons

- One lesson teaches one tightly scoped thing tied to the mission.
- It is short. The user finishes it quickly and gets one clear win.
- It sits just above what the learning records say the user knows.
- It names the best source to read or watch next.
- It links to other lessons and reference files.
- It reminds the user to ask follow-up questions.
- Make it clean and readable. Open it for the user if a command can.

## Make it stick

Knowledge goes in easily. Skill needs effort.

- Retrieval: the user recalls from memory before they see the answer.
- Spacing: return to earlier topics in later sessions.
- Interleaving: mix related problem types in practice.
- Feedback: tell the user at once whether an answer is right and why.

For quizzes, make all answers the same length. Vary where the right answer sits.

## Check answers

When the user answers a question, say first whether it is right. Then correct the one wrong idea, in two or three sentences. Give a memory aid when the same mistake comes back.

## Learning records

Write a record when the user shows real understanding, states prior knowledge, or drops a misconception. Coverage alone does not count. Records decide what to teach next.
