# This machine: pop-os

The desktop PC. Pop!_OS 24.04 with COSMIC on Wayland and an RTX 4070. It is often off, and claudebox wakes it.

- Use it for Unity, Blender and GPU jobs.
- `app-start unity [project]` and `app-start blender [folder]` open the programs in the desktop session. The default project is fishing-game.
- `app-start stop` ends only what `app-start` opened. Unsaved work is lost, so ask first.
- Unity and Blender MCP servers are set per project in `.mcp.json`. Do not add them at user scope.
- Other sessions may run Unity tests in worktrees. Check `pgrep -af Editor/Unity` before heavy jobs or a shutdown.
- Secure Boot uses its own MOK key. Do not touch it, rEFInd or the boot order.
- Its Tailscale name is `pop`.
