# This machine: claudebox

An old laptop that runs all day as the server for T3 Code and Claude Code. Debian 13, 16 GB RAM, no desktop, no GPU work.

- Use it for everything except Unity, Blender and GPU jobs. Those run on pop-os, see below.
- `pc-start` wakes pop-os and waits until SSH answers. The PC may be woken at any hour, and its screen turns off by itself.
- `ssh rene@pop` reaches pop-os over Tailscale. Use Tailscale names, because the router gives no fixed IPs.
- `ssh rene@pop app-start unity` opens Unity there. `blender` and `stop` work the same way.
- T3 Code runs as the systemd user service `t3code`. Restarting it ends the running sessions.
- The network is Wi-Fi, set in `/etc/network/interfaces`. A mistake there cuts off all remote access.

## Work that needs pop-os

The user starts tickets here. A ticket needs pop-os when it has the label `needs-pop`. Without the label, decide from the ticket: it needs pop-os if it changes or tests the Unity project, uses Blender or needs the GPU. Go, Docker, docs and plain .NET work stays here.

For a ticket that needs pop-os, the user has approved these steps in advance:

1. Run `pc-start`. If it exits with 0, go on. Exit code 3 means the PC is on but Linux does not answer, so the user is probably in Windows. Exit code 1 means it is off or not reachable. In both cases tell the user in one sentence that you are waiting, then run `pc-start --wait` in the background with a timeout of 2 hours. It tries every 20 minutes. Exit code 4 means run it again. Exit code 5 means 12 hours are over, so stop and tell the user. Never try to restart a PC that runs Windows.
2. Call `t3_environment_links` until pop-os answers. T3 Code there needs a few seconds after boot. If pop-os is not linked, call `t3_environment_link` with the hint `pop-os`.
3. Push the branch the work builds on. pop-os only sees what is on GitHub.
4. Find the project on pop-os with `t3_project_list` and its `environmentId`. FishScape is the project `fishing-game` there.
5. Start the ticket with `delegate_task`, with that `environmentId` and `projectId` as target and `isolation: "worktree"`. This is the one case where an agent starts work on another machine.
6. Put the ticket number, the base branch, the branch to push and the test commands into the task. Tell the child to check that its checkout contains the base commit before it starts.
7. When the child reports, fetch its branch and review the diff here.

Rules:

- Run only one ticket at a time that needs the open Unity Editor or Blender. Headless Unity tests may run in parallel.
- If `pc-start` woke the PC, it shuts itself down 15 minutes after the last agent or Unity test there. Do not shut it down yourself. If it was already on, it stays on.
