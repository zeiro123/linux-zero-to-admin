---
title: vim
module: 03
lesson: 14
difficulty: intermediate
time: 35 minutes
prerequisites: [03-13]
---

# vim

| | |
|---|---|
| Difficulty | Intermediate |
| Estimated time | 35 minutes |
| Prerequisites | Lesson 03.13 |

## What you will be able to do

- Move, edit and save in vim without leaving it to look up a key.
- Use operators with motions, which is the idea that makes vim fast.
- Search and replace across a file with confirmation.
- Configure the basics in `~/.vimrc` and recover a crashed edit.

## Why it matters

Vim is installed on nearly every Unix system, including minimal servers where nano is absent, and it is the only editor guaranteed to be there when a system is in single-user mode. An administrator who cannot edit in vim cannot fix a broken boot.

The mode model is the barrier. Once it clicks, editing a configuration file takes fewer keystrokes than in any other editor, and the same keys work over SSH with no mouse.

## In plain language

Vim has modes. In normal mode the keys are commands; in insert mode they type text. You switch between them, which feels strange for ten minutes and efficient afterwards.

Think of it as a manual gearbox: more control, more to learn, and once learned, smoother.

## Technically

Normal mode commands combine an **operator** with a **motion**: `d` (delete) plus `w` (word) gives `dw`; `c` (change) plus `i` (inside) plus `w` gives `ciw`, which replaces the word under the cursor. Repeating with `.` repeats the last change, and counts multiply: `3dd` deletes three lines.

Vim stores edits in a swap file; after a crash, reopening the file offers recovery. `~/.vimrc` holds configuration, and `:set` changes apply to the session.

## Diagram

```mermaid
flowchart LR
    N[Normal mode] -->|i, a, o| I[Insert mode]
    I -->|Esc| N
    N -->|: | C[Command mode]
    C -->|Enter| N
    N -->|v| V[Visual mode]
    V -->|Esc| N
```

Escape always returns to normal mode, which is where commands live.

## Commands

### Identifying

```bash
vim --version | head -3
```

```text
VIM - Vi IMproved 9.1 (2024 Jan 02, compiled Aug 18 2026 18:55:02)
Included patches: 1-948, 950-2141
Modified by team+vim@tracker.debian.org
```

Line by line: version, patch range, and the packager. `vim` on many systems is a small build (`vim-tiny`); the full one is `vim-nox` or `vim-enhanced` depending on the distribution.

### Essential keys

| Key | Action |
|---|---|
| `i`, `a`, `o` | Insert before, after, new line below |
| `Esc` | Back to normal mode |
| `:w`, `:q`, `:wq`, `:q!` | Write, quit, write and quit, quit without saving |
| `dd`, `yy`, `p` | Delete line, yank line, paste |
| `u`, `Ctrl-R` | Undo, redo |
| `/pattern`, `n` | Search, next match |
| `:%s/old/new/g` | Replace all |
| `:%s/old/new/gc` | Replace with confirmation |
| `gg`, `G` | Top, bottom |
| `:set number` | Line numbers |

## Files and configuration

| Path | Purpose |
|---|---|
| `~/.vimrc` | Personal configuration |
| `/etc/vim/vimrc` | System configuration on Debian family |
| `/etc/vimrc` | System configuration on RHEL family |
| `~/.filename.swp` | Swap file, used for crash recovery |

A minimal `~/.vimrc`:

```vim
set number
set expandtab
set shiftwidth=4
set tabstop=4
set ignorecase smartcase
syntax on
```

## Guided walkthrough

1. Open a copy of a configuration file.

   ```bash
   cp ~/lab/text/app.conf /tmp/vim-lab.conf && vim /tmp/vim-lab.conf
   ```

2. Turn on line numbers with `:set number`, then move with `gg` and `G`.

3. Change a value: move to the line, press `ciw`, type `8`, press `Esc`.

4. Search with `/timeout`, press `n`.

5. Replace across the file with confirmation: `:%s/= /: /gc`, then answer each prompt.

6. Save and quit with `:wq`. Reopen with `vim` and confirm the change with `grep`.

## Common mistakes

### Stuck in vim, cannot type

Cause: insert mode was never entered, or the terminal is confused.

Fix: press `Esc` then `i`. To leave without saving, `Esc`, `:q!`, Enter.

### `E45: 'readonly' option is set`

Cause: opening a file without permission, or `view` alias.

Fix: check the file permissions, or use `sudo vim`. Editing a copy is often safer.

### A swap file exists and vim asks what to do

Cause: a previous session crashed or is still open elsewhere.

Fix: read the prompt. Use `:recover` to restore, or delete the swap file only if you are sure no other session is editing.

### Paste turns into a cascade of indentation

Cause: autoindent applying to pasted text.

Fix: `:set paste`, paste, then `:set nopaste`. Newer vim handles bracketed paste automatically.

## Security notes

- `vim` can execute shell commands (`:!cmd`) and read modelines from files; a malicious file can run commands if modelines are enabled. Set `set nomodeline` when editing untrusted files.
- Editing files as root leaves swap files readable only by root; ensure the swap directory is not world-readable.
- `sudo vim` inherits root's environment; prefer `sudo -e` or `sudoedit`, which respects your own editor configuration safely.

## Who uses this

- System administrators: the editor available in rescue mode and on minimal servers.
- DevOps engineers: editing inside containers where only vim-tiny exists.
- Network engineers: vi is the common ancestor of vendor CLI editors.
- Security practitioners: inspecting files on a live system without adding software.
- Support staff: telling a user to press Escape is often the whole fix.

## Debian and RHEL differences

| Item | Debian family | RHEL family |
|---|---|---|
| Package | `vim` (tiny), `vim-nox` (full) | `vim-enhanced` |
| System config | `/etc/vim/vimrc` | `/etc/vimrc` |
| `vi` alternative | `update-alternatives` | `alternatives` |

## Exercises

**Beginner.** Open a copy of a file, enable line numbers, move to the last line and quit without saving.

**Intermediate.** Change one word using `ciw`, then undo it with `u`, then redo with Ctrl-R.

**Challenge.** Replace every occurrence of `info` with `warning` in a file with confirmation, then explain what `g` and `c` each do and what happens without them.

## Knowledge check

1. What are the three modes, and how do you return to normal mode?
2. What does an operator plus a motion do?
3. How do you save and quit, and how do you quit without saving?
4. What is a swap file for?
5. Why is `:set paste` sometimes necessary?

## Summary and further reading

Vim is normal, insert and command modes; operators combine with motions; `:wq` and `:q!` are the two exits you need. Configure with `~/.vimrc`, and treat the swap file as a recovery tool rather than an annoyance.

- Vim documentation: <https://www.vim.org/docs.php>
- `vimtutor` on any system with vim installed
- Vim help: `:help` inside vim

## Navigation

Previous: [nano](13-nano.md)
Next: [Module 04: Users and groups](../04-users-and-groups/README.md)
Module: [Module 03 overview](README.md)
