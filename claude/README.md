# Claude Code agents and skills

The prompts are written in Spanish.

| Path | What it does |
| --- | --- |
| `agents/investigador.md` | Researches one question and reports back with sources. Has no editing tools (Sonnet). |
| `agents/qa.md` | Independent reviewer with no context from the development. Reports problems, never fixes them (Opus). |
| `skills/fan-out/` | `/fan-out <question>`: splits a broad question across parallel researchers and merges the results. |
| `skills/consensus-debate/` | `/consensus-debate [consenso\|debate] <problem>`: agents vote on ideas or debate options in rounds. Uses a lot of tokens. Based on [agent-debate-skill](https://github.com/MagnusTautra/agent-debate-skill) (MIT). |

## Install

```shell
./install.sh
```

It copies the files into `~/.claude`, keeping a backup of any that differ.

The global `CLAUDE.md` is personal, so it isn't here: copy it by hand to
`~/.claude/CLAUDE.md`. Git ignores any `CLAUDE*.md` in this repo.

## Agent teams (optional)

Experimental, and they use many more tokens. This alias turns them on only for
the sessions you start with it:

```shell
alias claude-teams='CLAUDE_CODE_EXPERIMENTAL_AGENT_TEAMS=1 claude'
```
