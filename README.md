# skill-suite

Claude Code skills for working with agents that explain, ask before they decide, and write plainly. The suite has 18 skills and one output style. Most skills are adapted from Matt Pocock's skills and poteto's pstack. Three are new.

## How it works

- The output style `explain-and-ask` shapes every reply. Claude says what it will do and why, asks your decisions with a recommendation, and checks that you understood.
- Skills run for one job each. Some start on their own when the task matches. Others start only when you type their slash command.
- Work runs in parallel when that helps. One summary comes back in plain words. No progress logs.
- All text follows the `unslop` rules: short sentences, no filler, no dashes as punctuation.

## Skills

| Skill | Starts | What it does |
| --- | --- | --- |
| **Think and write** | | |
| `grilling` | auto or `/grilling` | Interviews you in numbered rounds until a plan is clear. Each question has a recommended answer. |
| `idea-to-words` | auto or `/idea-to-words` | Gets an idea out of your head and into text: interview, two or three wordings, polish. |
| `writing-fragments` | `/writing-fragments` | Collects raw fragments for a long text into one file. |
| `writing-shape` | `/writing-shape` | Shapes the fragments into a finished text, block by block. |
| `reframe` | `/reframe` | Teaches the expert terms for what you build and rewrites your description with them. |
| `unslop` | auto or `/unslop` | Removes AI tells from any text. Has extra rules for German. |
| **Build** | | |
| `guided-build` | `/guided-build` | Builds a change with you: grill, explain, parallel workers, verify, summary, check question. |
| `swarm` | `/swarm` | Runs several subagents in parallel and returns one report. |
| `to-spec` | `/to-spec` | Turns the conversation into a spec, as a GitHub issue or a local file. |
| `to-tickets` | `/to-tickets` | Breaks a spec into thin end-to-end tickets with their blockers. |
| `implement` | `/implement` | Builds one ticket or a whole spec, test first. Ready tickets run in parallel. |
| **Understand and learn** | | |
| `explain` | auto or `/explain` | Explains how code works, what a change does, or why it was built this way. |
| `wait-what` | `/wait-what` | Says the last message again, simpler and shorter. |
| `study` | `/study` | Teaches a topic over several sessions with lessons, practice and learning records. |
| **Review** | | |
| `code-review` | auto or `/code-review` | Parallel reviewers for bugs, spec, standards, security and tests. Only proven findings. You pick the fixes. |
| `science-review` | auto or `/science-review` | Checks whether ML, statistics or backtest results hold: leakage, splits, baselines, uncertainty, claims. |
| **Sessions** | | |
| `ketchup` | `/ketchup` | Catches you up in plain words and lists every decision waiting on you. |
| `handoff` | `/handoff` | Writes a note so a fresh session can continue the work. |

Details for each skill are in [docs/skills.md](docs/skills.md). The workflows are in [docs/workflow.md](docs/workflow.md).

## Install

You need Claude Code, git and bash. On Windows, use WSL or Git Bash.

```bash
git clone https://github.com/<you>/skill-suite.git ~/skill-suite
cd ~/skill-suite
./install.sh --link
```

`--link` puts symlinks into `~/.claude/skills` and `~/.claude/output-styles`. A later `git pull` updates the skills with no new install. Without `--link`, the script copies the files.

Then:

1. Restart Claude Code. It reads skill and style files at startup.
2. Run `/output-style explain-and-ask`.
3. To use the style in every project, add `"outputStyle": "explain-and-ask"` to `~/.claude/settings.json`.

The script skips a skill that already exists. Use `--force` to replace it, `--dry-run` to see what it would do, and `--uninstall` to remove the suite. If you installed Matt Pocock's skills or pstack before, remove skills with the same names first, or use `--force`.

On a machine with a file in `machines/<hostname>.md`, the script also installs `global/CLAUDE.md` and that file into `~/.claude`. On any other machine it skips both.

## Update

- Installed with `--link`: run `git pull` in the repo, then restart Claude Code.
- Installed by copy: run `git pull`, then `./install.sh --force`.

## Cloud, web and phone sessions

Cloud sessions start from a fresh copy of the project. They do not see your `~/.claude` folder. To bring the skills along, install them into the project and commit them:

```bash
~/skill-suite/install.sh --project ~/code/my-project
cd ~/code/my-project && git add .claude && git commit -m "Add skill suite"
```

Web, phone and Remote Control sessions can only select built-in output styles. Pick `Learning` or `Explanatory` there. The skills still work.

## Main workflow

```mermaid
flowchart LR
  A[grilling: your decisions] --> B[explain the plan]
  B --> C[swarm: parallel workers]
  C --> D[verify]
  D --> E[ketchup: plain summary]
  E --> F[you: answer, pick, approve]
  F -->|next step| B
```

This is `guided-build`. For a feature too big for one session, use `to-spec`, `to-tickets` and `implement`. See [docs/workflow.md](docs/workflow.md) for that path, writing, reviewing, studying and long sessions.

## Repository layout

```
skills/<name>/SKILL.md        one folder per skill, plus its reference files
output-styles/                the explain-and-ask output style
docs/                         workflow, skill reference, how to change skills
global/CLAUDE.md              personal rules for every project
machines/<hostname>.md        facts about one machine, installed only there
machines/bin, systemd         scripts and timer to wake pop-os and shut it down
install.sh                    install, update and uninstall
scripts/check.py              checks frontmatter, links and prose rules
THIRD_PARTY_NOTICES.md        credits and licenses of the adapted skills
```

## Change or add a skill

Read [docs/customizing.md](docs/customizing.md). Run `python3 scripts/check.py` before every commit.

## Credits and license

MIT. Skills adapted from [Matt Pocock's skills](https://github.com/mattpocock/skills) and [poteto's pstack](https://github.com/cursor/plugins/tree/main/pstack), both MIT. See [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md).
