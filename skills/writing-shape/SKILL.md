---
name: writing-shape
description: Shape a file of raw material into a finished text, paragraph by paragraph, with the user. Use after writing-fragments, or when the user has notes, a transcript or a draft to turn into an article, chapter or README.
disable-model-invocation: true
---

# Writing shape

The exploring is done. Commit to a structure and mine the raw file to fill it. Never edit the raw file. Write the text into a separate file. If the user gave no path, ask once.

## Loop

1. Read the raw file in full.
2. Settle with the user what the reader already knows. These concepts are grounded from the start.
3. Draft two or three openings. Each implies a different main point. The user picks one or mixes them.
4. Ask "given this opening, what does the reader need next?" Pull material from the raw file to answer. A block may only use grounded concepts. It grounds new ones as it lands.
5. Argue about the form of each block: paragraph, list, table, quote or code block. Each choice needs a reason.
6. Write each agreed block to the file at once. Re-read the file before every write.
7. Repeat steps 4 to 6 until the user says the text is done.
8. Run the unslop skill (`../unslop/SKILL.md`) over the whole text.

## Grounding

A concept is grounded when the reader knew it before the opening, or an earlier block explained it. A block that uses an ungrounded concept loses the reader. Ground it first. Keep a running list of grounded concepts.

## Questions to keep asking

- "What does this paragraph give the reader that the last one didn't?"
- "If I cut this, what breaks?"
- "Is this prose, or should it be a list? Why?"
- "This sentence does two jobs. Split it or pick one."
- "The opening promised X. We drifted to Y. Fix the thread or change the opening."

## Form choices

- Prose carries an argument. A list carries parallel items.
- A table fits when the same fields repeat three or more times.
- Quote when the exact words matter. Paraphrase when only the idea matters.

When the raw file lacks something, name the gap: "We need an example here and the notes have none. Give me one or we cut this part."
