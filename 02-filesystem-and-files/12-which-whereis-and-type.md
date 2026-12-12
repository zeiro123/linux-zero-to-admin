---
title: which, whereis and type
module: 02
lesson: 12
difficulty: beginner
time: 20 minutes
prerequisites: [02-11]
---

# which, whereis and type

| | |
|---|---|
| Difficulty | Beginner |
| Estimated time | 20 minutes |
| Prerequisites | Lesson 02.11 |

## What you will be able to do

- Explain how the shell finds a command.
- Use `type`, `command -v` and `which` for the questions they actually answer.
- Tell a builtin, an alias, a function and a binary apart.
- Diagnose "command not found" and "it runs the wrong version" in one step.

## Why it matters

A script runs an old version of a tool because `/usr/local/bin` came first in `PATH`. A support session fails because `cd` "does not exist" as a program: it is a builtin. An alias silently changes what `ls` does and confuses everyone reading the transcript.

Knowing how lookup works turns these into one-line answers.

## In plain language

When you type a word, the shell checks a list of places in order: aliases, functions, builtins, then the directories in `PATH`.

`type` tells you which of those won. `which` only looks at `PATH`, so it can be wrong about builtins and aliases.

## Technically

Command lookup order in bash: alias, function, builtin, then `PATH` search. `PATH` is a colon-separated list of directories searched left to right; the first match wins.

`type NAME` reports all layers; `type -a` reports every match in order; `type -t` prints just the category (`alias`, `keyword`, `function`, `builtin`, `file`).

`command -v NAME` prints the path or the name for a builtin, and returns a status, which makes it the correct test in scripts. `which` is an external program that searches `PATH` only; it knows nothing about aliases, functions or builtins.

`whereis` searches standard locations for a command, its source and its manual page. `hash` shows the shell's cache of resolved paths; `hash -r` clears it when a new binary appears.

## Diagram

```mermaid
flowchart TD
    W[You type ls] --> A{Alias?}
    A -->|yes| R1[Alias runs]
    A -->|no| F{Function?}
    F -->|yes| R2[Function runs]
    F -->|no| B{Builtin?}
    B -->|yes| R3[Builtin runs]
    B -->|no| P[PATH search, left to right]
    P --> R4[First match runs]
    P -->|none| E[command not found]
```

Only the last branch is a program on disk; the others run inside the shell.

## Commands

### type

```bash
type ls
type cd
```

```text
ls is hashed (/usr/bin/ls)
cd is a shell builtin
```

Line by line: `hashed` means the shell cached the path from an earlier lookup. `cd` is a builtin, so no file exists for it, which is why `which cd` is unhelpful.

```bash
type -a ls
```

```text
ls is /usr/bin/ls
ls is /bin/ls
```

Line by line: both paths resolve because `/bin` is a symlink to `/usr/bin` on a merged system; the shell reports both because both directories are in `PATH`.

### which

```bash
which ls
```

```text
/usr/bin/ls
```

Line by line: one path, from the first `PATH` entry that contains it. For a builtin, `which` usually prints nothing and exits non-zero. For an alias, behaviour varies by implementation, which is why it is a poor test in scripts.

### command -v

```bash
command -v ls
command -v cd
```

```text
/usr/bin/ls
cd
```

Line by line: the path for a program, the bare name for a builtin, and a non-zero status if nothing matches. This is the portable, script-safe form.

### whereis

```bash
whereis ls
```

```text
ls: /usr/bin/ls /usr/share/man/man1/ls.1.gz
```

Line by line: binary, source if present, and manual page. `whereis` uses a fixed set of directories, not `PATH`, so it can find things the shell would not run.

## Files and configuration

| Item | Where it lives |
|---|---|
| `PATH` | Environment variable, set in shell startup files |
| Shell hash table | In memory; `hash -r` clears it |
| Aliases | `~/.bashrc`, `/etc/profile.d/` |
| Functions | Startup files, or `source`d libraries |
| `whereis` search path | Compiled into the program |

## Guided walkthrough

1. Ask what a name is, three ways.

   ```bash
   type ls
   which ls
   command -v ls
   ```

2. Do the same for a builtin and a keyword.

   ```bash
   type cd
   type if
   command -v cd
   ```

3. Show all matches and explain the duplicates.

   ```bash
   type -a ls
   ```

4. Create an alias and watch lookup order change.

   ```bash
   alias ls='ls --color=never'
   type ls
   unalias ls
   ```

5. Clear the hash after installing a new binary.

   ```bash
   hash -r
   ```

## Common mistakes

### `which cd` prints nothing

Cause: `cd` is a builtin, not a file.

Fix: `type cd` or `command -v cd`.

### A script uses the wrong version

Cause: `PATH` order differs from an interactive shell, or the shell cached an old path.

Fix: call the absolute path in scripts, set `PATH` explicitly, and `hash -r` after installing.

### `command not found` for an installed package

Cause: the binary is not in `PATH`, or the package installed it under a different name.

Fix: `dpkg -L <package> | grep bin/` or `rpm -ql <package> | grep bin/`, then use the full path.

### An alias surprises a colleague

Cause: aliases are invisible in the transcript.

Fix: `type -a`, or `\ls` to bypass an alias for one command.

## Security notes

- `PATH` order is a privilege boundary: a writable directory early in `PATH` lets an attacker shadow a command.
- Root's `PATH` should never include `.` or user-writable directories.
- `hash` can be stale after a package upgrade; `hash -r` prevents running a deleted binary.
- Aliases and functions defined in a user's startup file do not exist for services, which is a feature.

## Who uses this

- System administrators: first diagnostic for "command not found" and version confusion.
- DevOps engineers: `PATH` inside containers differs from the host and from CI.
- Network engineers: vendor shells have their own lookup rules.
- Security practitioners: `PATH` hijacking is a standard persistence and privilege technique.
- Support staff: `type` answers "why does my command do something different".

## Debian and RHEL differences

| Item | Debian family | RHEL family |
|---|---|---|
| Default `PATH` for root | Includes `/usr/local/sbin` early | Includes `/usr/local/sbin` early |
| `which` implementation | Debian `which` | `which` package |
| `/bin` and `/usr/bin` | Merged via symlink | Merged via symlink |

## Exercises

**Beginner.** Use `type`, `which` and `command -v` on `ls`, `cd` and `if`. Record where the three disagree.

**Intermediate.** Create an alias, a function and a script with the same name, and determine which runs. Explain the order.

**Challenge.** A server runs an older `python3` than the one installed. Write the four commands that prove where each comes from, and the fix that does not break other packages.

## Knowledge check

1. What is the lookup order for a command in bash?
2. Why is `which` unsuitable in a script?
3. What does `type -a` add?
4. What does `hash -r` do, and when do you need it?
5. Why should `.` never be in root's `PATH`?

## Summary and further reading

Lookup is alias, function, builtin, then `PATH` left to right. `type` shows all layers, `command -v` is the script-safe test, `which` only sees `PATH`, and `whereis` searches standard locations. Clear the hash after installing.

- bash command search: <https://www.gnu.org/software/bash/manual/html_node/Command-Search-and-Execution.html>
- `man 1 type`, `man 1 command`, `man 1 whereis`

## Navigation

Previous: [find and locate](11-find-and-locate.md)
Next: [Module 03: Text and streams](../03-text-and-streams/README.md)
Module: [Module 02 overview](README.md)
