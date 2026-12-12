---
title: Absolute and relative paths
module: 02
lesson: 03
difficulty: beginner
time: 20 minutes
prerequisites: [02-02]
---

# Absolute and relative paths

| | |
|---|---|
| Difficulty | Beginner |
| Estimated time | 20 minutes |
| Prerequisites | Lesson 02.02 |

## What you will be able to do

- Tell an absolute path from a relative one at a glance.
- Use `.` and `..` deliberately rather than by habit.
- Explain why scripts should use absolute paths and interactive users should often use relative ones.
- Find your current directory and confirm it physically, past any symlinks.

## Why it matters

A cron job fails with "No such file or directory" although the file exists. The script used `data/input.csv`, which is relative to the working directory, and cron's working directory is the home directory. One absolute path fixes a class of bug that otherwise returns every time the job is moved.

The same distinction explains why `rm -rf ./tmp` and `rm -rf /tmp` are catastrophically different, and why a stray space in a path is dangerous.

## In plain language

An absolute path is a full address: number, street, city. A relative path is directions from where you are standing: "second door on the left".

Both are useful. Directions are shorter when you are already nearby, but useless to someone in another city.

## Technically

An **absolute path** begins with `/`, the root. It means the same thing from anywhere, for any process.

A **relative path** begins with anything else, including `.` or `..`. It is resolved against the **current working directory**, a property each process has.

Path components are separated by `/`. `.` means this directory, `..` means the parent. Paths are resolved component by component, and symlinks can be followed or not: `pwd` prints the logical path, `pwd -P` prints the physical one with symlinks resolved.

The working directory is inherited: a program you start begins in your current directory, unless it changes it. That is why `cd /tmp` then running a script changes what a relative path inside it means, and why services set their own working directory explicitly.

## Diagram

```mermaid
flowchart LR
    R["/"] --> H[home]
    H --> S[student]
    S --> L[lab]
    L --> F[fs]
    F --> D[docs]
    D --> P[report.txt]
    A[Absolute: /home/student/lab/fs/docs/report.txt] -.-> P
    C[From fs: docs/report.txt] -.-> P
    C2[From docs: ./report.txt or ../fs/docs/report.txt] -.-> P
```

The same file, three spellings. Only the first one means the same thing from every directory.

## Commands

### pwd

Purpose: print the working directory.

```bash
pwd
pwd -P
```

Output from the lab system: the first line is `pwd` after `cd ~/lab/fs`, the second after `cd docs`:

```text
/home/testimonychimbereng/lab/fs
/home/testimonychimbereng/lab/fs/docs
```

Line by line: the first is the logical path, which may contain symlinks; `-P` resolves them. On a system where `/home` is a symlink to another volume, the two differ, and that difference matters when comparing paths in logs.

### cd

Purpose: change the working directory.

```bash
cd /var/log
cd ..
cd ~
cd -
```

| Form | Meaning |
|---|---|
| `cd /var/log` | Absolute |
| `cd ..` | Parent of the current directory |
| `cd ~` or `cd` | Your home directory |
| `cd -` | The previous directory, and it prints it |
| `cd -P` | Change to the physical path, resolving symlinks |

`cd` is a shell builtin because the working directory belongs to the shell process; an external program could not change it.

### ls with an explicit path

Purpose: show that a command's arguments are resolved against the working directory.

```bash
cd /tmp
ls /home
ls home 2>&1 | head -2
```

The first lists `/home`; the second looks for `/tmp/home` and fails unless it exists. This is the mechanism behind most "it worked in my directory" bugs.

## Files and configuration

| Thing | Where it is defined |
|---|---|
| Working directory | Per process; see `/proc/<pid>/cwd` |
| `PATH` | Search list for command names, not for file arguments |
| `CDPATH` | Extra directories `cd` will try, if set |
| Home directory | `$HOME`, from the account database |
| Symlink targets | Stored in the inode of the link, resolved on access |

## Guided walkthrough

1. Record your position and its physical form.

   ```bash
   pwd; pwd -P
   ```

2. Build a relative path step by step.

   ```bash
   cd ~/lab/fs
   cd docs
   pwd
   cd ..
   pwd
   ```

3. Show that `..` is lexical, not magical.

   ```bash
   cd ~/lab/fs/shared
   pwd
   cd ..
   pwd
   ```

4. Use the previous-directory shortcut and watch it print.

   ```bash
   cd /tmp
   cd -
   ```

5. See a process's working directory.

   ```bash
   ls -l /proc/self/cwd
   ```

## Common mistakes

### `No such file or directory` for a file that exists

Cause: the path is relative and the working directory is not what you think, common under cron and systemd.

Fix: use an absolute path in scripts, or set the working directory explicitly in the service unit.

### `cd: too many arguments`

Cause: an unquoted path containing a space.

Fix: quote it. Tab completion inserts the quotes for you.

### `rm -rf` with a leading space

Cause: a stray space turns `rm -rf /tmp/foo` into `rm -rf / tmp/foo` in the worst case, or deletes the wrong relative path.

Fix: check the command line before pressing Enter, and use `--` plus absolute paths for destructive operations.

### Scripts that work only when started from their own directory

Cause: relative paths for configuration and data files.

Fix: resolve the script's own directory at start (`dir=$(cd "$(dirname "$0")" && pwd)`) and build paths from it.

## Security notes

- `PATH` lookup applies to command names: a script that calls `rsync` without a path can be made to run another `rsync` if `PATH` is wrong. Set `PATH` explicitly in privileged scripts.
- Symlinked directories can redirect a relative `cd` somewhere unexpected; `cd -P` and `pwd -P` make the physical location visible.
- Never trust a relative path in a file you did not create; canonicalise it before use.

## Who uses this

- System administrators: absolute paths in cron, units and scripts.
- DevOps engineers: working directory is part of a container's behaviour and often the cause of a broken entrypoint.
- Network engineers: same conventions in vendor shells, with different root handling.
- Security practitioners: path resolution is a common source of privilege bugs.
- Support staff: "where are you now" is answered by `pwd`.

## Debian and RHEL differences

| Item | Debian family | RHEL family |
|---|---|---|
| Home root | `/home` | `/home` |
| Root's home | `/root` | `/root` |
| Default shell working directory for services | `/` | `/` |

## Exercises

**Beginner.** From your home directory, reach `~/lab/fs/docs/report.txt` using an absolute path, a relative path and a path using `..`.

**Intermediate.** Create a symlink to a directory, `cd` into it, and compare `pwd` with `pwd -P`. Explain the difference.

**Challenge.** A cron job fails because of a relative path. Write the three changes you would make to the script so it works from any working directory, and explain why each is needed.

## Knowledge check

1. What makes a path absolute?
2. What does `..` mean, and why is it lexical rather than physical?
3. Why must `cd` be a shell builtin?
4. When do `pwd` and `pwd -P` differ?
5. Why do privileged scripts set `PATH` explicitly?

## Summary and further reading

Absolute paths mean the same thing everywhere; relative paths depend on the process's working directory. Scripts and services should use absolute paths or set their working directory; interactive users can use relative paths because they can see where they are.

- `man 7 path_resolution` describes how the kernel resolves a path
- `man 1p cd` and `man 1p pwd` for the POSIX definitions
- GNU coreutils `pwd`: <https://www.gnu.org/software/coreutils/manual/html_node/pwd-invocation.html>

## Navigation

Previous: [A tour of every top-level directory](02-top-level-directories-tour.md)
Next: [ls, cd and pwd](04-ls-cd-pwd.md)
Module: [Module 02 overview](README.md)
