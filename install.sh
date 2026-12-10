#!/usr/bin/env bash
# Install the skills and the output style into Claude Code.
#
#   ./install.sh                  copy into ~/.claude
#   ./install.sh --link           symlink into ~/.claude, so git pull updates them
#   ./install.sh --project DIR    copy into DIR/.claude, for cloud and web sessions
#   ./install.sh --force          replace skills that already exist
#   ./install.sh --dry-run        print what would happen
#   ./install.sh --uninstall      remove what this suite installed
set -euo pipefail

src="$(cd "$(dirname "$0")" && pwd)"
target="$HOME/.claude"
mode=copy
force=0
dry=0
uninstall=0

while [ $# -gt 0 ]; do
  case "$1" in
    --link) mode=link ;;
    --project) shift; target="$(cd "${1:?--project needs a directory}" && pwd)/.claude" ;;
    --force) force=1 ;;
    --dry-run) dry=1 ;;
    --uninstall) uninstall=1 ;;
    -h|--help) sed -n '2,10p' "$0"; exit 0 ;;
    *) echo "Unknown option: $1" >&2; exit 2 ;;
  esac
  shift
done

run() { if [ "$dry" = 1 ]; then echo "would run: $*"; else "$@"; fi; }

place() { # place <source> <destination>
  local from="$1" to="$2"
  if [ -e "$to" ] || [ -L "$to" ]; then
    if [ "$force" = 0 ]; then
      echo "skip  $to exists. Use --force to replace it."
      return
    fi
    run rm -rf "$to"
  fi
  if [ "$mode" = link ]; then run ln -s "$from" "$to"; else run cp -R "$from" "$to"; fi
  [ "$dry" = 1 ] || echo "$mode  $to"
}

run mkdir -p "$target/skills" "$target/output-styles"

for dir in "$src"/skills/*/; do
  name="$(basename "$dir")"
  if [ "$uninstall" = 1 ]; then run rm -rf "$target/skills/$name"; echo "removed $target/skills/$name"
  else place "${dir%/}" "$target/skills/$name"; fi
done

for file in "$src"/output-styles/*.md; do
  name="$(basename "$file")"
  if [ "$uninstall" = 1 ]; then run rm -f "$target/output-styles/$name"; echo "removed $target/output-styles/$name"
  else place "$file" "$target/output-styles/$name"; fi
done

[ "$uninstall" = 1 ] && exit 0

cat <<MSG

Done. Next steps:
1. Restart Claude Code so it reads the new files.
2. Turn on the output style with /output-style explain-and-ask
3. To make it the default, add "outputStyle": "explain-and-ask" to ~/.claude/settings.json
MSG
