# This machine: claudebox

An old laptop that runs all day as the server for T3 Code and Claude Code. Debian 13, 16 GB RAM, no desktop, no GPU work.

- Use it for everything except Unity, Blender and GPU jobs. Those belong on pop-os. The user picks the machine in T3 Code.
- `pc-start` wakes pop-os and waits until SSH answers.
- `ssh rene@pop` reaches pop-os over Tailscale. Use Tailscale names, because the router gives no fixed IPs.
- `ssh rene@pop app-start unity` opens Unity there. `blender` and `stop` work the same way.
- Do not start agents on pop-os.
- T3 Code runs as the systemd user service `t3code`. Restarting it ends the running sessions.
- The network is Wi-Fi, set in `/etc/network/interfaces`. A mistake there cuts off all remote access.
