---
title: The prompt and command syntax
module: 01
lesson: 08
difficulty: beginner
time: 30 minutes
prerequisites: [01-07]
---

# The prompt and command syntax

| | |
|---|---|
| Difficulty | Beginner |
| Estimated time | 30 minutes |
| Prerequisites | Lesson 01.07 |

## What you will be able to do

- Read a prompt and say who you are, where you are and whether you are root.
- Break any command line into command, options and arguments.
- Use short, long and combined options, and explain the difference.
- Quote an argument correctly, so the shell passes what you meant.

## Why it matters

Most "the command did not work" reports are not command failures. They are arguments the shell changed before the command saw them: a filename with a space split in two, a `*` expanded, a variable that was empty. An administrator who can read a command line and predict what the shell will do fixes these in seconds.

Reading the prompt also prevents the most expensive mistake in this course: running a destructive command as root on the wrong machine because the prompt looked familiar.

## In plain language

The prompt is the shell saying "ready, and here is where you are". Everything you type until Enter is one command line.

A command line has three parts: what to run, how to change its behaviour, and what to run it on. The shell is the one that decides which words reach the program, and it does more than split on spaces.

## Technically

The default bash prompt is built from the variable `PS1`, using escape sequences:

| Sequence | Expands to | Example |
|---|---|---|
| `\u` | Username | `student` |
| `\h` | Hostname, short | `ubu-lab` |
| `\H` | Full hostname | `ubu-lab.example` |
| `\w` | Working directory, home abbreviated | `~/lab` |
| `\W` | Last part of the working directory | `lab` |
| `\$` | `#` for root, `$` for others | `$` |
| `\t` | Time, 24-hour | `14:03:22` |
| `\d` | Date | `Sat Dec 12` |
| `\!` | History number | `512` |
| `\n` | Newline | |

`PS2` is the continuation prompt, shown when a command is unfinished. `PS4` is the trace prefix used by `set -x`.

A command line is tokenised by the shell into words, and then **expansions** are applied before the command runs: brace expansion, tilde expansion, variable expansion, command substitution, arithmetic expansion, word splitting and pathname expansion (globbing). Quoting controls which of those happen. That order is the reason `"$var"` and `$var` are different.

Options come in three shapes: short (`-l`), long (`--long`), and combined short (`-la` means `-l -a`). POSIX utilities accept options before operands; GNU utilities generally accept them anywhere, and `--` ends option parsing so a filename beginning with `-` can be passed.

## Diagram

```mermaid
flowchart LR
    L[Command line] --> T[Tokenise into words]
    T --> E[Expansions: brace, tilde, variable, command, arithmetic]
    E --> S[Word splitting and globbing, unless quoted]
    S --> R[Command runs with options and arguments]
    R --> X[Exit status]
```

Quoting is what stops the fourth stage from changing your words.

## Commands

### Reading and setting the prompt

Purpose: see the current prompt definition and change it for the session.

```bash
echo "PS1 is: ${PS1:-unset}"
```

On the lab system the text after the colon was empty, because the shell was started without the interactive startup files that normally set a prompt. On a normal login you would see something like `\u@\h:\w\$`.

Set one and inspect it:

```bash
PS1='\u@\h:\w\$ '
echo "$PS1"
```

Line by line: the single quotes stop the shell expanding the escapes now; `PS1` stores the literal text; bash expands the escape sequences each time it draws the prompt. That is why the prompt reflects a `cd` immediately.

### Command, options, arguments

Purpose: the three parts of every command line.

```bash
ls -l /var/log
```

| Part | Token | Meaning |
|---|---|---|
| Command | `ls` | The program to run |
| Option | `-l` | Long format |
| Argument | `/var/log` | What to list |

```bash
ls -lh --sort=size /var/log
```

Line by line: `-lh` is a combined short option: long format plus human-readable sizes. `--sort=size` is a long option with a value attached by `=`. `--` on its own would end option parsing:

```bash
ls -- -strange-filename
```

### Quoting

Purpose: control what the shell expands.

```bash
echo "Today is $(date +%F)"
echo 'Today is $(date +%F)'
```

First line: double quotes allow command substitution, so the date is inserted. Second: single quotes prevent it, so the literal text is printed. Backslash escapes a single character outside quotes and inside double quotes.

```bash
echo "\$HOME is $HOME"
```

Line by line: `\$HOME` prints the literal text `$HOME`; `$HOME` is expanded to the path. Inside double quotes, `\` escapes `$`, backtick, `"`, `\` and newline; everything else is literal.

### help and type

Purpose: ask the shell about its own builtins, and find out what a name is.

```bash
help echo | head -4
```

```text
echo: echo [-neE] [arg ...]
    Write arguments to the standard output.

    Display the ARGs, separated by a single space character and followed by the
```

Line by line: the synopsis shows options in brackets, then a description. `help` only knows shell builtins; for external commands, use `man`. `type -a` tells you which kind of thing a name is, which decides whether `help` or `man` is the right tool.

## Files and configuration

| File | Purpose |
|---|---|
| `~/.bashrc` | Interactive bash settings, including `PS1` and aliases |
| `/etc/bash.bashrc` | System-wide interactive settings on Debian family |
| `~/.inputrc`, `/etc/inputrc` | Readline behaviour: key bindings, completion |
| `~/.bash_history` | Command history, written when a session ends |

## Guided walkthrough

1. Inspect the prompt variable.

   ```bash
   echo "PS1 is: ${PS1:-unset}"
   ```

2. Set a prompt that shows user, host, directory and privilege, and confirm it changes after `cd`.

   ```bash
   PS1='\u@\h:\w\$ '
   cd /var/log
   ```

3. Break a command into parts.

   ```bash
   ls -lh --sort=size /var/log
   ```

4. Pass an argument that begins with a dash.

   ```bash
   touch -- -dashfile && ls -- -dashfile && rm -- -dashfile
   ```

5. Compare quoted and unquoted expansion.

   ```bash
   name="my file.txt"
   printf '%s\n' $name
   printf '%s\n' "$name"
   ```

   The first prints two words, the second one word. This is the single most common scripting bug in the course.

6. Ask the shell what a name is.

   ```bash
   type -a ls
   ```

## Common mistakes

### `bash: cd: too many arguments`

Cause: an unquoted path with a space produced two words.

Fix: quote it: `cd "my folder"`. Tab completion quotes for you, which is a reason to use it.

### `ls: cannot access '-l'`

Cause: options placed after `--`, which ends option parsing.

Fix: put options before `--`; use `--` only to protect operands that begin with a dash.

### A variable is empty and the command complains

Cause: `$var` when the variable was never set, or was set in a different shell.

Fix: use `${var:-default}` or `"${var:?message}"` to fail clearly. Check with `echo "[$var]"` so an empty value is visible.

### The prompt does not change after editing `~/.bashrc`

Cause: the file is read at shell start.

Fix: `source ~/.bashrc`, or open a new terminal. `source` runs the file in the current shell, which is why the change applies.

## Security notes

- A prompt that shows the full path and user is a safety feature. Set `PS1` to include `\u@\h` before running anything destructive.
- Never paste a command from a web page into a root shell without reading it: `curl ... | bash` is arbitrary code with your privileges.
- A filename beginning with `-` can imitate an option; use `--` and quote operands.
- Command substitution in a prompt (`\$(...)`) runs a program for every prompt draw; do not do it on a busy system.

## Who uses this

- System administrators: prompt discipline prevents wrong-host mistakes.
- DevOps engineers: quoting rules decide whether a pipeline passes one argument or five.
- Network engineers: the same syntax appears in vendor CLIs with different quoting rules.
- Security practitioners: unquoted expansions are a common injection path in scripts.
- Support staff: asking a user to run `pwd` and paste the prompt gives useful context.

## Debian and RHEL differences

| Item | Debian family | RHEL family |
|---|---|---|
| System interactive rc | `/etc/bash.bashrc` | `/etc/bashrc` |
| Default prompt | Distribution-styled, often with git support | Simple user, host, path |
| `ls` colour aliases | Defined in `~/.bashrc` | Defined in `/etc/profile.d/` |

## Exercises

**Beginner.** Set a prompt showing user, host and full path, then move to three directories and record how it changes.

**Intermediate.** Write three `printf` commands that print `my file.txt` correctly, using different quoting, and explain each.

**Challenge.** A colleague's script fails with `too many arguments`. Describe the two ways you would find the offending line without running the script, and the fix you would apply.

## Knowledge check

1. Which variable holds the primary prompt, and where is it normally set?
2. What is the difference between `-lh` and `--sort=size`?
3. What does `--` do on a command line?
4. Why do `$name` and `"$name"` behave differently?
5. What is the order of expansions before a command runs?

## Summary and further reading

The prompt shows identity and location; the command line is tokenised and expanded before anything runs; quoting controls expansion. Read every command line as three parts and quote every variable you did not create in the same line.

- bash prompt escape sequences: <https://www.gnu.org/software/bash/manual/html_node/Controlling-the-Prompt.html>
- bash expansion order: <https://www.gnu.org/software/bash/manual/html_node/Shell-Expansions.html>
- POSIX utility syntax guidelines: <https://pubs.opengroup.org/onlinepubs/9799919799/basedefs/V1_chap12.html>

## Navigation

Previous: [bash, zsh and sh](07-bash-zsh-and-sh.md)
Next: [Getting help with man, info and apropos](09-getting-help-man-info-apropos.md)
Module: [Module 01 overview](README.md)
