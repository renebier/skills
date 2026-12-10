# Changing and adding skills

## Skill file format

Each skill is a folder in `skills/` with a `SKILL.md`. The folder name and the `name` field must match.

```markdown
---
name: my-skill
description: What it does in one sentence. Use for "trigger phrase", "another phrase", or the situation where it helps.
disable-model-invocation: true
---

# My skill

Steps in short sentences.
```

- `description` decides when Claude starts the skill on its own. Name the job, then the phrases and situations that should trigger it. Keep it under 1024 characters.
- `disable-model-invocation: true` makes the skill slash-only. Claude does not start it on its own. Use it for skills that are long or that you want to call on purpose.
- `argument-hint` shows a hint after the slash command.

Put long reference material in extra files next to `SKILL.md` and link them. Claude reads them only when needed.

## Calling another skill

Link it by path: `the swarm skill (../swarm/SKILL.md)`. Claude reads the file and follows it. Do not rely on the Skill tool for this, because it refuses slash-only skills. `scripts/check.py` fails when a link points to a missing skill.

## Writing rules

Every file follows the `unslop` skill. In short:

- One idea per sentence. Active voice.
- No em dashes, en dashes or hyphens as dashes. Use a period or a comma.
- A colon only before a list or an example.
- Sentence case headings. Straight quotes.
- No filler, no AI vocabulary, no hedging beyond one "may".

`scripts/check.py` catches the mechanical rules. Read your text once more for the rest.

## Checks

```bash
python3 scripts/check.py
```

It checks:

- frontmatter: `name` matches the folder, `description` exists and fits;
- links between skills;
- prose: dashes, curly quotes and banned words, outside code blocks;
- docs: every skill appears in `README.md` and has a section in `docs/skills.md`.

## Adding a skill

1. Create `skills/<name>/SKILL.md`.
2. Add a row to the table in `README.md`.
3. Add a section to `docs/skills.md`.
4. If the skill comes from another project, add it to `THIRD_PARTY_NOTICES.md` with its license.
5. Run `python3 scripts/check.py`.
6. Run `./install.sh --link` again, or `--force` for copies, and restart Claude Code.

## Testing a skill

Start a fresh session and ask for the job in your own words. Check that the skill starts, or call it with its slash command. Watch for steps it skips. A rule that Claude breaks twice belongs in a check or a clearer step, not in more text.
