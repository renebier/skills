# This machine: pop-os

The desktop PC. Pop!_OS 24.04 with COSMIC on Wayland and an RTX 4070. It is often off, and claudebox wakes it.

- Use it for Unity, Blender and GPU jobs.
- `app-start unity [project]` and `app-start blender [folder]` open the programs in the desktop session. The default project is fishing-game.
- `app-start stop` ends only what `app-start` opened. Unsaved work is lost, so ask first.
- Unity and Blender MCP servers are set per project in `.mcp.json`. Do not add them at user scope.
- Other sessions may run Unity tests in worktrees. Check `pgrep -af Editor/Unity` before heavy jobs or a shutdown.
- Secure Boot uses its own MOK key. Do not touch it, rEFInd or the boot order.
- Its Tailscale name is `pop`.
- Agents on claudebox may send tickets here. Never start agents on claudebox from here.
- For a ticket in a worktree, open that worktree with `app-start unity <worktree>/unity`. First check that no other editor is open, because `app-start` does not switch projects. If the user's editor is open, ask.
- Push the finished branch to GitHub, because the agent on claudebox reviews it from there.
- When claudebox woke this PC, `pc-autooff` shuts it down after 15 minutes without a running agent or Unity test. A popup gives the user 60 seconds to keep it on. `pc-autooff status` shows the state, and `pc-autooff disarm` keeps the PC on. This script is the only thing that may shut down without asking.
- Unity and Blender windows opened with `app-start` do not keep the PC on. Save your work before you finish.
