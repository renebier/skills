# Working in this repository

This repo holds Claude Code skills and one output style. See `README.md` for the overview and `docs/customizing.md` for the file format.

- Write every file through the rules in `skills/unslop/SKILL.md`.
- Link other skills by path, as `../<name>/SKILL.md`.
- When you add, rename or remove a skill, update `README.md`, `docs/skills.md` and, for adapted skills, `THIRD_PARTY_NOTICES.md`.
- Run `python3 scripts/check.py` before every commit. It must report 0 problems.
