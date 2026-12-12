---
title: nano
module: 03
lesson: 13
difficulty: beginner
time: 15 minutes
prerequisites: [03-01]
---

# nano

| | |
|---|---|
| Difficulty | Beginner |
| Estimated time | 15 minutes |
| Prerequisites | Lesson 03.01 |

## What you will be able to do

- Open, edit and save a file without reading a manual first.
- Search and replace, and jump to a line number.
- Configure a default with a config file so the same settings apply every time.
- Know when to leave nano for vim.

## Why it matters

An incident is not the moment to learn a modal editor. Nano is available on almost every system, shows its own key bindings on screen, and lets a tired administrator make one change and save it without risk of a mode mistake.

It is also the editor that does not lock you into a command set: the keys it shows are the keys it uses.

## In plain language

Nano is a text editor that behaves like a notepad: type, save, exit. The menu at the bottom is always visible, so you do not have to remember shortcuts.

`^` in that menu means Ctrl.

## Technically

Nano is a small, curses-based editor. It edits in one buffer, writes on save, and keeps a `.filename.swp`-style lock file (`~/.local/share/nano/` for backups if enabled). It has no modes: every key types text unless it is a shortcut.

Configuration lives in `/etc/nanorc` and `~/.nanorc`, with syntax highlighting definitions under `/usr/share/nano/`.

## Diagram

```mermaid
flowchart LR
    O[nano file] --> E[Edit buffer]
    E -->|Ctrl-O, Enter| W[Write]
    E -->|Ctrl-X| Q{Unsaved changes?}
    Q -->|yes| P[Prompt to save]
    Q -->|no| X[Exit]
```

The only two decisions are write and exit, and it asks before losing work.

## Commands

### Opening and identifying

```bash
nano --version | head -2
```

```text
 GNU nano, version 8.7.1
 (C) 2026 the Free Software Foundation and various contributors
```

Line by line: version, then copyright. Version matters for feature availability, such as `--linenumbers` in newer releases.

### Editing

```bash
nano ~/lab/text/app.conf
```

| Key | Action |
|---|---|
| `Ctrl-O`, Enter | Write the file |
| `Ctrl-X` | Exit, prompting to save |
| `Ctrl-W` | Search |
| `Ctrl-\` | Search and replace |
| `Ctrl-K` | Cut the current line |
| `Ctrl-U` | Paste |
| `Ctrl-G` | Help |
| `Alt-U` | Undo |
| `Ctrl-_` then number | Go to line |

## Files and configuration

| Path | Purpose |
|---|---|
| `/etc/nanorc` | System-wide defaults |
| `~/.nanorc` | Personal defaults |
| `/usr/share/nano/*.nanorc` | Syntax highlighting |

Useful lines in `~/.nanorc`:

```ini
set linenumbers
set autoindent
set tabsize 4
set mouse
include "/usr/share/nano/*.nanorc"
```

## Guided walkthrough

1. Open a copy so the original is safe.

   ```bash
   cp ~/lab/text/app.conf /tmp/nano-lab.conf && nano /tmp/nano-lab.conf
   ```

2. Change `workers = 4` to `workers = 8`, then press Ctrl-O and Enter, then Ctrl-X.

3. Confirm the change without opening the editor again.

   ```bash
   grep workers /tmp/nano-lab.conf
   ```

4. Search inside nano with Ctrl-W for `timeout`, and go to the end to see the result.

5. Add `set linenumbers` to `~/.nanorc` and reopen the file to see line numbers.

## Common mistakes

### `Error opening terminal: unknown`

Cause: `TERM` is unset or wrong, common in cron or an unusual terminal.

Fix: set `TERM=xterm`, or edit with `sed` when no terminal is available.

### Changes lost after Ctrl-X

Cause: answering "No" to the save prompt, or exiting with a terminal that swallowed the prompt.

Fix: save with Ctrl-O before leaving; watch the prompt at the bottom.

### Backup files appear

Cause: `set backup` with a backup directory configured.

Fix: check `~/.nanorc` and the backup directory under `~/.local/share/nano/`.

### Indentation changes unexpectedly

Cause: `autoindent` combined with pasted text.

Fix: toggle with `Alt-I` or disable `autoindent` in the config.

## Security notes

- Editing a file as root with nano is fine; editing a file you do not own will fail at save, which is safer than silently copying.
- Nano creates temporary backup files that can contain secrets; check the backup directory if you edit credential files.
- Syntax highlighting is cosmetic; it does not validate configuration.

## Who uses this

- System administrators: the reliable editor in an incident.
- DevOps engineers: quick edits in containers where vim may be absent.
- Network engineers: small changes on appliances.
- Security practitioners: reading and annotating configuration on a live system.
- Support staff: giving a user instructions that match the on-screen menu.

## Debian and RHEL differences

| Item | Debian family | RHEL family |
|---|---|---|
| Package | `nano` | `nano` |
| Default config | `/etc/nanorc` | `/etc/nanorc` |
| Syntax files | `/usr/share/nano/` | `/usr/share/nano/` |

## Exercises

**Beginner.** Open a copy of `app.conf`, change one value, save, and prove the change with `grep`.

**Intermediate.** Enable line numbers and mouse support in `~/.nanorc`, then open a file and jump to line 3.

**Challenge.** Write a one-paragraph decision rule for when you would use nano rather than vim on a production server, and state the risk of each choice.

## Knowledge check

1. What does `^` mean in nano's menu?
2. Which keys save and exit?
3. Where is the personal configuration file?
4. What causes `Error opening terminal: unknown`?
5. What does `set backup` create?

## Summary and further reading

Nano is the editor that shows its own keys: open, type, Ctrl-O, Ctrl-X. Configure it once with `~/.nanorc`, and keep it as the reliable option when a terminal or a tired brain is the constraint.

- `man 1 nano` and `man 1 nanorc`, installed with the package
- `/usr/share/doc/nano/` on Debian-family systems

## Navigation

Previous: [cut, sort, uniq, tr, wc and diff](12-cut-sort-uniq-tr-wc-diff.md)
Next: [vim](14-vim.md)
Module: [Module 03 overview](README.md)
