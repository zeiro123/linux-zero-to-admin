---
title: Symbolic and numeric modes
module: 05
lesson: 03
difficulty: beginner
time: 20 minutes
prerequisites: [05-02]
---

# Symbolic and numeric modes

| | |
|---|---|
| Difficulty | Beginner |
| Estimated time | 20 minutes |
| Prerequisites | Lesson 05.02 |

## What you will be able to do

- Convert between `rwx` and octal without stopping to think.
- Use symbolic modes for edits and numeric modes for exact states.
- Apply the three special bits and read their octal positions.
- Explain what `chmod -R` does and when it is wrong.

## Why it matters

Documentation uses both notations: `chmod 644` in one place, `chmod u=rw,go=r` in another. An administrator who can only read one of them copies commands without understanding them, which is how a directory ends up with the wrong mode after a recursive change.

The special bits (SUID, SGID, sticky) are a fourth octal digit that appears in every audit and is easy to miss.

## In plain language

Numeric modes are a three-digit code: each digit is the sum of read (4), write (2) and execute (1) for owner, group, others.

Symbolic modes are instructions: add this, remove that, set exactly this.

## Technically

| Bit | Value |
|---|---|
| `r` | 4 |
| `w` | 2 |
| `x` | 1 |

Each class (user, group, other) adds its bits: `rwx` = 7, `rw-` = 6, `r-x` = 5, `r--` = 4.

A leading fourth digit carries the special bits: `4` SUID, `2` SGID, `1` sticky. `4755` is SUID plus `rwxr-xr-x`; `2775` is SGID; `1777` is sticky.

Symbolic forms take a class (`u`, `g`, `o`, `a`), an operator (`+`, `-`, `=`) and permissions (`r`, `w`, `x`, `s`, `t`). `u+s` sets SUID; `g+s` sets SGID; `+t` sets sticky.

`chmod -R` applies the mode to every file and directory below, which is rarely correct: directories need execute, files usually do not.

## Diagram

```mermaid
flowchart LR
    N["640"] --> A[6 = rw-]
    N --> B[4 = r--]
    N --> C[0 = ---]
    S["4755"] --> D[special: SUID]
    S --> E["755 = rwxr-xr-x"]
```

Three digits for classes, an optional fourth for special bits.

## Commands

### Numeric

```bash
chmod 640 file.txt; stat -c '%a %A' file.txt
chmod 600 file.txt; stat -c '%a %A' file.txt
chmod 704 file.txt; stat -c '%a %A' file.txt
```

```text
640 -rw-r-----
600 -rw-------
704 -rwx---r--
```

Line by line: `704` is an odd but valid mode: owner read, write and execute; group nothing; other read. It shows that the digits are independent sums, not a ladder.

### Symbolic

```bash
chmod u+x,g-w,o=r file.txt; stat -c '%a %A' file.txt
```

```text
704 -rwx---r--
```

Line by line: the symbolic edit produced the same result as `chmod 704`. Symbolic is better when you know the delta; numeric is better when you know the target state.

### Recursive, and why it is dangerous

```bash
mkdir -p /tmp/tree/sub; touch /tmp/tree/sub/f
chmod -R 640 /tmp/tree
ls -ld /tmp/tree /tmp/tree/sub; ls -l /tmp/tree/sub/f
```

After this, the directories are `640` and cannot be traversed by anyone but the owner, and even the owner cannot `cd` into them without execute. `chmod -R` applied a file mode to directories.

## Files and configuration

| Notation | Meaning | Example |
|---|---|---|
| `755` | `rwxr-xr-x` | directory, public read |
| `644` | `rw-r--r--` | file, public read |
| `600` | `rw-------` | private file |
| `2775` | SGID directory | shared group write |
| `1777` | sticky directory | `/tmp` |
| `u=rw,go=` | symbolic exact | same as 600 |

## Guided walkthrough

1. Practise conversion: write the octal for `rw-r-----`, then check.

   ```bash
   chmod 640 /tmp/mode.txt 2>/dev/null || touch /tmp/mode.txt; chmod 640 /tmp/mode.txt; stat -c '%a' /tmp/mode.txt
   ```

2. Build a mode symbolically and read it back numerically.

   ```bash
   chmod a=r,u+w /tmp/mode.txt; stat -c '%a %A' /tmp/mode.txt
   ```

3. Set and clear the special bits and watch the fourth digit.

   ```bash
   chmod 4755 /tmp/mode.txt; stat -c '%a %A' /tmp/mode.txt
   chmod u-s /tmp/mode.txt; stat -c '%a %A' /tmp/mode.txt
   ```

4. Show the recursive trap in a scratch tree.

   ```bash
   mkdir -p /tmp/rt/d; chmod -R 640 /tmp/rt; ls -ld /tmp/rt /tmp/rt/d
   ```

## Common mistakes

### Directories end up `644` after `chmod -R`

Cause: a file mode applied to directories.

Fix: `find /path -type d -exec chmod 755 {} +` and `find /path -type f -exec chmod 644 {} +`, or use `chmod -R u+rwX,go+rX` where the capital `X` adds execute only to directories and already-executable files.

### `chmod 644` on a script

Cause: copying the file default.

Fix: scripts need `755` or `750`; `644` removes execution.

### Misreading `4755` as "four thousand seven hundred"

Cause: the leading digit is not a value in the same scale.

Fix: read it as SUID plus `755`.

## Security notes

- `chmod 777` and `chmod -R 777` are findings; they remove the control the mode system provides.
- A SUID bit on a script is ignored by Linux, which is why SUID matters only for binaries.
- Recursive changes on `/` or `/etc` are how systems become unbootable; always scope with `find`.
- World-writable without sticky lets any user replace another's files.

## Who uses this

- System administrators: daily mode work and careful recursive changes.
- DevOps engineers: build artefacts must be `644`, deploy scripts `755`.
- Network engineers: same notation in vendor guides.
- Security practitioners: modes are the first thing an audit checks.
- Support staff: translating a vendor's `chmod` command into what it actually does.

## Debian and RHEL differences

| Item | Debian family | RHEL family |
|---|---|---|
| Default files | 644 via umask 022 | 644 via umask 022 |
| Default directories | 755 | 755 |
| `X` support | GNU coreutils | GNU coreutils |

## Exercises

**Beginner.** Convert `rwxr-x---`, `rw-rw----` and `r--r--r--` to octal, then verify with `chmod` and `stat`.

**Intermediate.** Use a symbolic mode to add execute for directories only, across a tree, without touching files.

**Challenge.** A tree must be readable by a group, writable by nobody but the owner, and traversable by that group. Write the two `find` commands that achieve it and explain why a single `chmod -R` cannot.

## Knowledge check

1. What are the numeric values of r, w and x?
2. What does the leading digit in `2775` mean?
3. When is symbolic notation better?
4. Why is `chmod -R` usually wrong?
5. What does a capital `X` do?

## Summary and further reading

Numeric modes describe a state; symbolic modes describe a change. The fourth digit carries SUID, SGID and sticky. Recursive changes need `find` with type filters, not `chmod -R`.

- `man 1 chmod`, `man 2 chmod`
- GNU coreutils `chmod`: <https://www.gnu.org/software/coreutils/manual/html_node/chmod-invocation.html>

## Navigation

Previous: [rwx on directories](02-rwx-on-directories.md)
Next: [chmod, chown and chgrp](04-chmod-chown-chgrp.md)
Module: [Module 05 overview](README.md)
