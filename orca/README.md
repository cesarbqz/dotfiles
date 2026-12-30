# Orca + Claude Code

AstroNvim-style keys for [Orca](https://github.com/stablyai/orca): `⌥Space` as
leader (through Karabiner-Elements, only while Orca is in front) and direct `⌥`
shortcuts. Also the Orca theme and plugins, and basic Claude Code settings.
**macOS only.**

## Install

1. Install Orca from its [releases](https://github.com/stablyai/orca/releases).
   **Not `brew install orca`**: that is a different app.
2. Install Claude Code and sign in.
3. Open Orca and leave it open (its plugins need it), then run:

   ```shell
   ./install.sh
   ```

4. Open Karabiner-Elements and grant, in System Settings: the driver extension,
   *Karabiner-Elements Privileged Daemons* under Login Items, and
   *Karabiner-Core-Service* under both Accessibility and Input Monitoring.
5. Reload the shortcuts in Orca (Settings › Shortcuts) or restart it.

Test it: `⌥Space` `f` `f` opens the file finder.

The script turns plugins on in Orca, since a fresh install ships with them off.
Plugins that run code are never approved for you: the script prints what they ask
for and the command to accept them. The newest version is installed; the one in
`plugins.txt` is only a reference.

## Keys

`⌥Space` shows a menu with every key (its text is in Spanish).

| Leader + | Action |
| --- | --- |
| `e` `w` `c` `q` | Explorer, save, close tab, close pane |
| `\` `\|` | Split down, split right |
| `[` `]` | Previous, next tab |
| `ff` `fw` `fb` | Files, text in files, tabs and workspaces |
| `gg` `gd` `gp` | Source control, file changes, PR checks |
| `ac` `an` `as` | New Claude, new default agent, send review notes |
| `tt` `th` `tv` `tf` | Terminal: tab, below, right, floating |
| `uw` `uZ` `ub` `ur` | Word wrap, zoom pane, left sidebar, right sidebar |

| Direct | Action |
| --- | --- |
| `⌥h` `⌥l` | Previous, next pane (in order, not by direction) |
| `⌥j` `⌥k` | Next, previous workspace |
| `⌥⇧h` `⌥⇧l` | Previous, next tab |
| `⌥m` | Zoom pane |

## Changing things

These files are **copied**, not linked. After changing something on this machine:

```shell
./install.sh --save && git diff
```

- Leader keys: edit `MAPS` in `~/.config/karabiner/orca-astronvim.py` and run it
  with `python3`.
- Direct shortcuts: Orca's Settings › Shortcuts, or `~/.orca/keybindings.json`.
- `dismiss-notices.js` silences the "Terminal shortcut handled" notices.

Not versioned: sessions, credentials, Claude hooks and permissions, and Claude
plugins from local folders.
