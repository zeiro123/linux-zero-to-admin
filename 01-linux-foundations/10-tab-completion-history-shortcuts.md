---
title: Tab completion, history and keyboard shortcuts
module: 01
lesson: 10
difficulty: beginner
time: 25 minutes
prerequisites: [01-08]
---

# Tab completion, history and keyboard shortcuts

| | |
|---|---|
| Difficulty | Beginner |
| Estimated time | 25 minutes |
| Prerequisites | Lesson 01.08 |

## What you will be able to do

- Complete commands, paths, variables and options with Tab, and know when completion will not help.
- Search your command history and reuse a command safely.
- Use the readline editing keys that work in every bash session.
- Configure history size and de-duplication for a shared or root account.

## Why it matters

Typing long paths by hand produces typos, and a typo in a path with `rm` is expensive. Completion is not a convenience: it is the mechanism that guarantees the argument exists before you press Enter.

History is the other half. An incident review asks what was run on a server at 02:14; the history file answers it, or does not, depending on how the account is configured.

## In plain language

Tab completion is the shell finishing your sentence from what it can see: files, directories, commands and options.

History is the shell remembering what you typed. The up arrow walks backwards; Ctrl-R searches. Both save typing, and both can save you from retyping a command you only half remember.

## Technically

Line editing is provided by **readline**, a library that bash and many other programs use. It owns the key bindings: moving by word, deleting to the end of the line, searching history, and inserting a completion.

Completion is a set of rules: bash knows commands, filenames, variables, users, hosts and, with `bash-completion` installed, each program's options. Pressing Tab twice lists the possibilities when several match.

History is written to `HISTFILE` (default `~/.bash_history`) when a session ends, subject to `HISTSIZE` (in memory) and `HISTFILESIZE` (in the file). `HISTCONTROL` decides whether duplicates and lines starting with a space are recorded. `HISTIGNORE` excludes patterns.

Commands that matter in this lesson are readline builtins: `bind` for keys, `history` for the list, and `fc` for editing a previous command in an editor.

## Diagram

```mermaid
flowchart TD
    K[Key pressed] --> R[readline]
    R -->|Tab| C{Completion rule}
    C -->|unique| I[Insert the rest]
    C -->|several| L[List candidates]
    C -->|none| B[Bell, nothing]
    R -->|Ctrl-R| H[Search history]
    H --> M[Match shown in the prompt]
    M -->|Enter| X[Execute]
    M -->|Esc or Ctrl-G| A[Abandon]
```

Readline sits between the keyboard and the shell: keys are interpreted before the shell ever sees a line.

## Commands

### bind

Purpose: list and change key bindings.

```bash
bind -l | wc -l
```

```text
176
```

Line by line: `bind -l` lists the names of all readline functions; the count tells you how much behaviour is available. In a session without a terminal, bash warns `line editing not enabled` and the list is still printed, because the functions are defined even when no terminal is attached.

To see what a key does:

```bash
bind -P | grep reverse-search-history
```

To bind a key yourself, for example Ctrl-R to the usual search:

```bash
bind '"\C-r": reverse-search-history'
```

That binding is already the default; the command shows the syntax, which is `bind '"<key>": <function>'`.

### history

Purpose: list, search and manage recorded commands.

```bash
history | tail -5
```

Options that matter:

| Option | Effect |
|---|---|
| `history 20` | Show the last twenty entries |
| `history -c` | Clear the in-memory list |
| `history -w` | Write the list to `HISTFILE` now |
| `history -d <n>` | Delete one entry |

`history` shows the in-memory list for the current session. `~/.bash_history` shows what previous sessions saved, and the two are not the same until the session ends.

### Searching with Ctrl-R

Press Ctrl-R and type part of a previous command. The most recent match appears; press Ctrl-R again for older matches, Enter to run it, or Esc then edit. This is the fastest way to recover a long command, and it works in any bash session with a terminal.

### compgen

Purpose: the engine behind completion, usable in scripts and for counting.

```bash
compgen -c | wc -l
compgen -b | wc -l
```

On the lab system: 7728 command names and 61 builtins. `compgen -f` completes filenames, `-v` variables, `-u` users, `-A function` functions.

## Files and configuration

| File | Purpose |
|---|---|
| `~/.bash_history` | Saved history, written at session end |
| `~/.inputrc` | Readline configuration: keys, completion behaviour |
| `/etc/inputrc` | System-wide readline defaults |
| `/etc/bash_completion` | Completion rules on Debian family |
| `/etc/profile.d/` | System-wide shell settings, including history size |

Useful settings in `~/.bashrc`:

```bash
HISTSIZE=10000
HISTFILESIZE=20000
HISTCONTROL=ignoreboth
HISTIGNORE="ls:cd:pwd:history"
shopt -s histappend
```

Line by line: `HISTSIZE` is how many lines are kept in memory, `HISTFILESIZE` how many in the file. `ignoreboth` means ignore duplicates and lines beginning with a space; the space trick is how you run something without recording it. `HISTIGNORE` drops trivial commands. `histappend` appends rather than overwrites, which matters when several shells share an account.

## Guided walkthrough

1. In a terminal, type `ls /usr/sha` and press Tab. It should complete to `/usr/share/`.

2. Type `ls /usr/share/do` and press Tab twice. You should see the candidates, or a completion to `doc` if unique.

3. Complete a command name: type `syst` and press Tab; expect `systemctl` if installed.

4. Search history: press Ctrl-R, type `uname`, then press Enter to run the match.

5. Inspect history size and behaviour in your shell.

   ```bash
   echo "HISTSIZE=$HISTSIZE HISTFILESIZE=$HISTFILESIZE HISTCONTROL=${HISTCONTROL:-unset}"
   ```

6. Read the last entries the file holds from previous sessions.

   ```bash
   tail -5 ~/.bash_history
   ```

7. Find out what a key is bound to.

   ```bash
   bind -P | grep -E "kill-line|beginning-of-line"
   ```

## Common mistakes

### Tab completes nothing in a script

Cause: readline only exists in interactive shells with a terminal.

Fix: completion is a user interface feature. Scripts must not depend on it.

### History does not contain a command

Cause: the line began with a space and `HISTCONTROL` includes `ignorespace`, or the shell exited abnormally and never wrote the file.

Fix: check `HISTCONTROL`; write explicitly with `history -w` before a risky step if the record matters.

### History from several shells overwrites itself

Cause: `histappend` is not set, so each shell writes the whole list at exit.

Fix: `shopt -s histappend` in `~/.bashrc`.

### Secrets in history

Cause: a password passed as an argument, for example `mysql -p secret`.

Fix: never pass secrets as arguments; use a prompt, a file with restrictive permissions, or a credential helper. Then remove the entry with `history -d` and rewrite the file.

## Security notes

- `~/.bash_history` is readable by that user and by root; it records what you ran, including paths to sensitive files. Treat it as evidence and as a leak risk.
- Root's history is especially sensitive; some hardened systems disable it or forward it to a central log.
- A leading space hides a command from history only if configured; do not rely on it for secrets.
- Attackers often read and clear history. Module 13 covers detecting that with `auditd`, which does not depend on the shell.

## Who uses this

- System administrators: completion prevents typos in paths that matter.
- DevOps engineers: history review during an incident is faster than reading logs for command context.
- Network engineers: vendor CLIs mimic these keys, so the habit transfers.
- Security practitioners: history tampering is a common post-exploitation step.
- Support staff: asking a user for the exact command from history beats reconstructing it.

## Debian and RHEL differences

| Item | Debian family | RHEL family |
|---|---|---|
| System-wide settings | `/etc/bash.bashrc`, `/etc/profile` | `/etc/bashrc`, `/etc/profile` |
| Completion package | `bash-completion` | `bash-completion` |
| Default `HISTCONTROL` | Often `ignoreboth` in Ubuntu's `~/.bashrc` | Often unset; check `/etc/profile` |

## Exercises

**Beginner.** Use Tab to build a path to a nested directory without typing its full name, then run the command.

**Intermediate.** Configure `HISTSIZE`, `HISTCONTROL` and `histappend` in your `~/.bashrc`, open two shells, run commands in both, and confirm nothing is lost.

**Challenge.** Find every command in your history that used `sudo`, and write a single pipeline that lists them with their history numbers. Explain how you would remove one specific entry.

## Knowledge check

1. What is readline responsible for?
2. Which file stores history, and when is it written?
3. What does `HISTCONTROL=ignoreboth` do?
4. Why does completion not work in a script?
5. Why is root's history a security concern?

## Summary and further reading

Readline provides completion and editing; history provides memory across sessions. Turn on `histappend`, set a size that suits the machine, and never put a secret in a command line that history will record.

- bash readline documentation: <https://www.gnu.org/software/bash/manual/html_node/Readline-Init-File.html>
- bash history builtins: <https://www.gnu.org/software/bash/manual/html_node/Bash-History-Builtins.html>
- bash-completion project: <https://github.com/scop/bash-completion>

## Navigation

Previous: [Getting help with man, info and apropos](09-getting-help-man-info-apropos.md)
Next: [Text encoding, locale and time zone](11-text-encoding-and-locale.md)
Module: [Module 01 overview](README.md)
