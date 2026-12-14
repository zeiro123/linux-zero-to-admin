---
title: Shebang and execution
module: 11
lesson: 01
difficulty: beginner
time: 20 minutes
prerequisites: [10-08]
---

# Shebang and execution

| | |
|---|---|
| Difficulty | Beginner |
| Estimated time | 20 minutes |
| Prerequisites | Lesson 10.08 |

## What you will be able to do

- Explain what the kernel does with `#!` and when it matters.
- Predict what happens with no shebang, a wrong shebang, or no execute bit.
- Choose between `./script`, `bash script` and a `PATH` install.
- Recognise the `bad interpreter` error and fix it.

## Why it matters

A script that runs for you and fails for cron is usually an execution problem: a missing shebang, a relative interpreter path, or a file that lost its execute bit when copied. The error messages are terse, and knowing the mechanism makes them obvious.

## In plain language

`#!` is not a comment to the kernel: the first two bytes tell it which program should interpret the file. With no execute bit there is nothing to execute, and with no shebang the kernel falls back to the shell that asked.

## Technically

When a file starts with `#!`, the kernel runs `<interpreter> <path> <args>`. The line may carry one argument, so `#!/usr/bin/env bash` works by letting `env` find `bash` on `PATH`.

If the execute bit is missing, `./script` fails with `Permission denied` while `bash script` still works. If the interpreter path is wrong, you get `bad interpreter`.

## Diagram

```mermaid
flowchart LR
    A[./script] --> B{execute bit?}
    B -->|no| C[Permission denied]
    B -->|yes| D{shebang?}
    D -->|yes| E[kernel runs interpreter with script path]
    D -->|no| F[shell fallback or ENOEXEC]
```

Two checks before your code runs at all.

## Commands

### Four ways to start a script

```bash
printf '#!/bin/bash\necho "ran by the kernel"\n' > exec.sh; chmod +x exec.sh; ./exec.sh
printf 'echo "no shebang, run directly"\n' > noshebang.sh; chmod +x noshebang.sh; ./noshebang.sh
printf 'echo "run via interpreter"\n' > interp.sh; bash interp.sh
printf '#!/nonexistent/sh\necho x\n' > badinterp.sh; chmod +x badinterp.sh; ./badinterp.sh
```

```text
ran by the kernel
no shebang, run directly
run via interpreter
bash: ./badinterp.sh: /nonexistent/sh: bad interpreter: No such file or directory
```

Line by line: the first runs via the shebang. The second worked because this shell execs a non-ELF file with itself when there is no shebang; do not rely on it, since a different parent shell or a direct `execve` from cron behaves differently. The third bypasses the shebang entirely. The fourth is the `bad interpreter` error, which means the path after `#!` does not exist on this system.

## Files and configuration

| Item | Purpose |
|---|---|
| `#!/bin/bash` | Absolute interpreter path |
| `#!/usr/bin/env bash` | `PATH`-resolved interpreter |
| `chmod +x` | Execute bit |
| `install -m 755` | Copy and set mode in one step |

## Guided walkthrough

1. Check the mode and first line together.

   ```bash
   ls -l script.sh; head -1 script.sh
   ```

2. Prove `bash script` ignores the shebang.

   ```bash
   printf '#!/bin/false\necho still-ran\n' > x.sh; bash x.sh; ./x.sh
   ```

3. Show the `env` form is portable.

   ```bash
   printf '#!/usr/bin/env bash\ncommand -v bash\n' > p.sh; chmod +x p.sh; ./p.sh
   ```

4. Find scripts that are not executable.

   ```bash
   find ~/bin /usr/local/bin -maxdepth 1 -type f ! -perm -u+x 2>/dev/null | head
   ```

## Common mistakes

### Script works interactively, fails in cron

Cause: cron runs it with a minimal environment and no shell fallback.

Fix: shebang on line one, absolute paths inside, execute bit set.

### CRLF line endings from Windows

Cause: the shebang line ends with `\r`, so the interpreter is `/bin/bash\r`.

Fix: `dos2unix`, or set `.gitattributes`; the error reads `bad interpreter: No such file or directory` with a visible `^M`.

### `#!/usr/bin/env bash -e`

Cause: it looks like passing a flag.

Fix: only one argument is portable. Put `set -e` on its own line.

## Security notes

- A script in a world-writable directory with `PATH` ahead of system paths is an execution hijack; keep `PATH` under control in privileged scripts.
- `#!/usr/bin/env bash` picks the first `bash` on `PATH`, which is a risk under `sudo` with an inherited `PATH`.
- Never run a downloaded script by `curl | bash`; save it, read it, then run it.
- Set `umask` deliberately when a script creates files that others may read.

## Who uses this

- System administrators: cron and systemd entry points.
- DevOps engineers: container entrypoints.
- Network engineers: vendor scripts on appliances.
- Security practitioners: execution paths and hijacks.
- Support staff: "it works for me" cases.

## Debian and RHEL differences

| Item | Debian family | RHEL family |
|---|---|---|
| `/bin/bash` | present | present |
| `dash` as `/bin/sh` | yes | no; `/bin/sh` is bash |
| `dos2unix` | package | package |

## Exercises

**Beginner.** Create a script with and without a shebang, run both, and explain the difference.

**Intermediate.** Produce a `bad interpreter` error deliberately and fix it.

**Challenge.** Write the first ten lines of a script that would run identically from cron, from systemd, and from an interactive shell, and justify each line.

## Knowledge check

1. What does the kernel do with a shebang?
2. Why does `bash script` work without an execute bit?
3. What causes `bad interpreter`?
4. Why prefer `env` for portability?
5. Why can the no-shebang case behave differently under cron?

## Summary and further reading

The shebang tells the kernel which interpreter to use; the execute bit decides whether the kernel is involved at all. Set both, and prefer one portable argument.

- `man 2 execve`, `man 5 script`
- `man 1 env`

## Navigation

Previous: [Module 10 overview](../10-remote-access/README.md)
Next: [Variables and quoting](02-variables-and-quoting.md)
Module: [Module 11 overview](README.md)
