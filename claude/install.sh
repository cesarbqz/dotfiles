#!/bin/sh
# copies the Claude Code agents and skills into ~/.claude (or $CLAUDE_CONFIG_DIR).
# safe to re-run: files that change are kept as <name>.bak-<timestamp>.
# they are copied, not linked, so edits made on a machine never land in this
# public repo by accident.
set -eu

here=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)
target="${CLAUDE_CONFIG_DIR:-$HOME/.claude}"
stamp=$(date +%Y%m%d%H%M%S)

cd "$here"
find agents skills -type f -name '*.md' | sort | while IFS= read -r file; do
  dest="$target/$file"
  if cmp -s "$file" "$dest"; then echo "ok $dest"; continue; fi
  mkdir -p "$(dirname "$dest")"
  if [ -e "$dest" ]; then
    cp -p "$dest" "$dest.bak-$stamp"
    echo "  backup: $dest.bak-$stamp"
  fi
  cp "$file" "$dest"
  echo "installed $dest"
done

[ -e "$target/CLAUDE.md" ] || echo "note: no $target/CLAUDE.md; it is personal and not versioned, copy it by hand"
command -v claude >/dev/null 2>&1 || echo "missing Claude Code: https://code.claude.com/docs"
echo "done — open a new Claude Code session to use them"
