#!/bin/bash
# Claude Code status line.
# Mirrors the LEFT side of the user's Powerlevel10k prompt only:
#   dir (p10k-style shortened path) + vcs (git branch with dirty marker).
# Deliberately excludes prompt_char, model, context usage, output style,
# and any right-prompt segments (kubecontext, aws, gcloud, virtualenv, etc).
#
# Managed by the statusline-setup agent. Ask Claude (via that agent) to
# make further changes to this file.

input=$(cat)
cwd=$(printf '%s' "$input" | jq -r '.cwd // .workspace.current_dir // empty' 2>/dev/null)
[ -z "$cwd" ] && cwd="$PWD"

# --- Directory segment: ~ for home, last 2 components kept full, ---
# --- earlier components shortened to their first character.      ---
home="$HOME"
if [ -n "$home" ] && [ "${cwd#"$home"}" != "$cwd" ]; then
  rel="${cwd#"$home"}"
  rel="${rel#/}"
  prefix="~"
else
  rel="${cwd#/}"
  prefix=""
fi

if [ -z "$rel" ]; then
  dir_display="${prefix:-/}"
else
  IFS='/' read -r -a parts <<< "$rel"
  n=${#parts[@]}
  out=""
  i=0
  for part in "${parts[@]}"; do
    i=$((i + 1))
    if [ "$n" -le 2 ] || [ "$i" -gt "$((n - 2))" ]; then
      short="$part"
    elif [ "${part:0:1}" = "." ]; then
      short="${part:0:2}"
    else
      short="${part:0:1}"
    fi
    out="${out:+$out/}$short"
  done
  if [ -n "$prefix" ]; then
    dir_display="$prefix/$out"
  else
    dir_display="/$out"
  fi
fi

# --- Git segment: branch name + "*" if the worktree is dirty. ---
# --- Silently omitted when cwd is not a git repo or git is missing. ---
git_display=""
if command -v git >/dev/null 2>&1 && git -C "$cwd" --no-optional-locks rev-parse --is-inside-work-tree >/dev/null 2>&1; then
  branch=$(git -C "$cwd" --no-optional-locks symbolic-ref --short HEAD 2>/dev/null)
  [ -z "$branch" ] && branch=$(git -C "$cwd" --no-optional-locks rev-parse --short HEAD 2>/dev/null)
  if [ -n "$branch" ]; then
    dirty=""
    [ -n "$(git -C "$cwd" --no-optional-locks status --porcelain 2>/dev/null)" ] && dirty="*"
    git_display="${branch}${dirty}"
  fi
fi

if [ -n "$git_display" ]; then
  printf '\033[2;36m%s\033[0m \033[2;33m%s\033[0m' "$dir_display" "$git_display"
else
  printf '\033[2;36m%s\033[0m' "$dir_display"
fi
