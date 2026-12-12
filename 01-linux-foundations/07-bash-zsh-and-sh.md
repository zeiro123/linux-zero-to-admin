---
title: bash, zsh and sh
module: 01
lesson: 07
difficulty: beginner
time: 30 minutes
prerequisites: [01-06]
---

# bash, zsh and sh

| | |
|---|---|
| Difficulty | Beginner |
| Estimated time | 30 minutes |
| Prerequisites | Lesson 01.06 |

## What you will be able to do

- Identify which shell you are running and which one a script will use.
- Explain what `sh` actually is on your system, and why it matters.
- Write a script that runs under both `sh` and `bash`, or declare bash when it does not.
- Recognise the bash features that break when a script is run by `sh`.

## Why it matters

A script works interactively, fails under cron, and the error is a syntax error on a line that looks fine. The cause is usually the shebang: the script used bash features but was started as `sh`, and on Ubuntu `sh` is `dash`, which does not have them.

The same class of failure appears when a script written on a server is run on a Mac, or inside a minimal container image where bash is absent.

## In plain language

A shell is a program that reads commands and runs them. There are several, and they disagree about details.

`sh` is the standard: the minimum every Unix-like system promises. `bash` is a bigger shell with extras. `zsh` is another with different extras. Writing for `sh` is like writing for the smallest phone on the market: if it works there, it works anywhere.

## Technically

`sh` is a specification (POSIX) more than a program. On Ubuntu and Debian, `/bin/sh` is a symbolic link to `dash`, a small, fast, strict implementation. On the RHEL family it is bash running in POSIX mode. Distributions may change this, and a script that assumes one will break on the other.

bash adds, among many things: `[[ ]]` for tests, arrays, `local`, process substitution, brace expansion, `<<<` here-strings, `function` keyword, and `$'...'` quoting. zsh adds its own: glob qualifiers, associative arrays by default, better completion, `setopt` behaviours.

Rules that keep scripts portable:

| Need | POSIX (`sh`) | bash extension |
|---|---|---|
| Test | `[ ... ]` with `=` and `-eq` | `[[ ... ]]` with `==` and `=~` |
| String length | `${#var}` | same, plus more |
| Arrays | not available | `arr=(a b c)` |
| Local variables | not available | `local x` |
| Here-string | not available | `<<< "text"` |
| Arithmetic | `$(( ... ))` | same |

The **shebang** (`#!/bin/sh` or `#!/bin/bash`) is how the kernel picks the interpreter. Without one, the script is run by whatever shell invokes it, which is how "it worked in my terminal" happens.

## Diagram

```mermaid
flowchart TD
    S[Script starts] --> H{Shebang?}
    H -->|#!/bin/bash| B[bash executes it]
    H -->|#!/bin/sh| SH[dash or bash-in-posix-mode]
    H -->|none| P[Caller's shell executes it]
    B --> OK[bash features work]
    SH --> C{Portable syntax?}
    C -->|Yes| OK2[runs, same behaviour]
    C -->|No| ERR[syntax error or wrong result]
```

The shebang decides which grammar the script is read with. Without it, the grammar is whatever the caller happened to provide.

## Commands

### Identifying the shell

Purpose: find out what is running your session and what a script would use.

```bash
echo "$SHELL"
ps -p $$ -o comm=
```

`$SHELL` is your login shell from the account database. `ps -p $$` shows the process that is actually running the current shell, which can differ: start `bash` from `zsh` and `$SHELL` still says zsh.

### bash --version

```bash
bash --version | head -1
```

```text
GNU bash, version 5.3.9(1)-release (x86_64-pc-linux-gnu)
```

Line by line: the implementation, the version, the release, the target. Version matters: bash 4 added associative arrays, bash 5 changed some expansion behaviour. A script written for 5 may fail on 3.2, which is what macOS ships.

### ls -l /bin/sh

Purpose: see which implementation `sh` really is.

```bash
ls -l /bin/sh
```

```text
lrwxrwxrwx 1 root root 4 Feb  2  2026 /bin/sh -> dash
```

Line by line: `sh` is a symbolic link of four characters pointing at `dash`. If your script uses `[[ ]]`, dash will fail with `[[: not found` or a syntax error, because it is reading bash syntax with a POSIX parser.

### type -a

Purpose: show every way a name resolves: builtin, alias, function, binary.

```bash
type -a echo
```

```text
echo is a shell builtin
echo is /usr/bin/echo
echo is /bin/echo
```

Line by line: the builtin wins, which is why `echo -e` behaviour depends on the shell, not on the binary. `/usr/bin/echo` and `/bin/echo` are usually the same file on a merged-`/usr` system; `type` lists both paths because both directories exist in the filesystem view.

### Counting what the shell provides

Purpose: see how much of what you type is built in.

```bash
compgen -b | wc -l
compgen -c | wc -l
```

On the lab system, 61 builtins and 7728 command names. Builtins run inside the shell process, so they can change shell state; external commands cannot. `cd` must be a builtin for that reason: an external program changing its own directory would not move your shell.

## Files and configuration

| File | Read by |
|---|---|
| `/etc/profile` | Login shells, all users |
| `/etc/bash.bashrc` | Interactive bash, Debian family |
| `~/.bashrc` | Interactive non-login bash |
| `~/.bash_profile`, `~/.profile` | Login shells |
| `/etc/zsh/zshrc`, `~/.zshrc` | zsh |
| `/etc/shells` | Valid login shells for the system |

## Guided walkthrough

1. Identify your login shell and running shell.

   ```bash
   echo "$SHELL"
   ps -p $$ -o comm=
   ```

2. Identify what `sh` is.

   ```bash
   ls -l /bin/sh
   ```

3. Run the same command under both interpreters and compare.

   ```bash
   bash -c 'echo $BASH_VERSION'
   sh -c 'echo ${BASH_VERSION:-not bash}'
   ```

4. Show that a bash feature fails under `sh`.

   ```bash
   sh -c 'if [[ 1 == 1 ]]; then echo yes; fi'
   ```

5. Show the portable form that works in both.

   ```bash
   sh -c 'if [ 1 = 1 ]; then echo yes; fi'
   ```

6. Check which shells exist on the machine.

   ```bash
   cat /etc/shells
   ```

## Common mistakes

### `[[: not found` or `syntax error: unexpected "then"`

Cause: bash syntax run by `sh` (dash).

Fix: change the shebang to `#!/bin/bash` if you need bash, or rewrite the test with `[ ]`. Decide once, and state it at the top of the file.

### `local: not found`

Cause: `local` is not POSIX; dash does not have it.

Fix: declare at the top level, or use bash. Do not rely on `local` in a `sh` script.

### Script works by hand, fails under cron

Cause: cron runs `/bin/sh` with a minimal environment, not your interactive shell with your `~/.bashrc`.

Fix: use an explicit shebang, set `PATH` inside the script, and avoid depending on aliases or functions from your rc files.

### `Bad substitution` inside a container

Cause: a minimal image has no bash, so `#!/bin/bash` fails outright, or busybox `sh` is used with bash syntax.

Fix: check the image, install bash deliberately, or keep scripts POSIX.

## Security notes

- `sh` scripts inherit the environment they are started with. A script that trusts `PATH` can be made to run a different binary; set `PATH` explicitly in scripts that run as root.
- Shell functions and aliases from your rc files do not exist for services; do not rely on them for anything privileged.
- `bash -c "$string"` executes arbitrary text. Never build that string from untrusted input.

## Who uses this

- System administrators: cron and boot scripts are where portability bugs surface.
- DevOps engineers: CI runners and containers often have neither bash nor the same bash version.
- Network engineers: vendor appliances ship busybox `sh`, not bash.
- Security practitioners: shell injection is an input-handling defect, not a shell defect.
- Support staff: the first question for a script failure is which shell ran it.

## Debian and RHEL differences

| Question | Debian family | RHEL family |
|---|---|---|
| `/bin/sh` | `dash` | `bash` in POSIX mode |
| Default interactive shell | bash | bash |
| bash location | `/usr/bin/bash`, also `/bin/bash` | `/usr/bin/bash` |
| zsh package | `zsh` | `zsh` |

## Exercises

**Beginner.** Record `$SHELL`, the running shell process and what `/bin/sh` points to.

**Intermediate.** Write a five-line script using `[[ ]]` and run it with `sh` and with `bash`. Record both errors or successes.

**Challenge.** Rewrite that script so it runs under both interpreters, then add a test at the top that exits with a clear message if bash is required and missing.

## Knowledge check

1. What is the difference between `sh` the specification and `sh` the program?
2. Which three bash features most often break a portable script?
3. What decides which interpreter runs a script?
4. Why must `cd` be a shell builtin?
5. Why can `$SHELL` disagree with the shell you are actually running?

## Summary and further reading

`sh` is the portable minimum and, on Debian-family systems, dash. bash adds features that are convenient and not portable. The shebang decides the grammar; without it, the caller decides. Write for `sh` unless you have a reason, and declare bash when you do.

- POSIX shell specification: <https://pubs.opengroup.org/onlinepubs/9799919799/utilities/V3_chap02.html>
- bash manual: <https://www.gnu.org/software/bash/manual/>
- dash project: <http://gondor.apana.org.au/~herbert/dash/>

## Navigation

Previous: [Terminal, console, TTY and shell](06-terminal-console-tty-and-shell.md)
Next: [The prompt and command syntax](08-the-prompt-and-command-syntax.md)
Module: [Module 01 overview](README.md)
