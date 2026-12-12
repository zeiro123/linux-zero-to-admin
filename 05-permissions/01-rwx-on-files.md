---
title: rwx on files
module: 05
lesson: 01
difficulty: beginner
time: 20 minutes
prerequisites: [04-11]
---

# rwx on files

| | |
|---|---|
| Difficulty | Beginner |
| Estimated time | 20 minutes |
| Prerequisites | Module 04 |

## What you will be able to do

- State exactly what read, write and execute mean on a regular file.
- Explain why write permission implies truncation, not editing in place.
- Predict whether a user can read, modify or run a file.
- Recognise when a permission problem is really a directory problem.

## Why it matters

A service cannot read its configuration file although `chmod 777` was applied to the file: the directory above it denies traversal. A script will not run although it is executable: the filesystem is mounted `noexec`.

These two failures account for most permission tickets, and both are invisible if you only look at the file's own mode.

## In plain language

Read means you may look. Write means you may change the contents. Execute means the system may run it as a program.

On a file, those three are independent; on a directory, they mean something else entirely, which is the next lesson.

## Technically

For a regular file:

| Bit | Meaning | Effect |
|---|---|---|
| `r` | Read | `cat`, `less`, reading by a program |
| `w` | Write | Modify the contents, truncate, append |
| `x` | Execute | Run as a program or script |

Write on a file permits opening it with `O_TRUNC`, which is why saving a file does not require read permission. It also permits `mmap` writes, so a writable file can be modified without ever reading it with `cat`.

Execute on a script requires the interpreter to be able to read the script; execute on a binary requires only that the kernel can load it. That asymmetry explains "Permission denied" on a script whose mode includes `x` but whose read bit is absent for you.

## Diagram

```mermaid
flowchart LR
    F[File mode 640] --> O[Owner: read, write]
    F --> G[Group: read]
    F --> X[Other: none]
    O --> P[cat, edit]
    G --> Q[cat only]
    X --> R[denied]
```

Three classes, three bits each, checked in order.

## Commands

### Reading a mode

```bash
ls -l file.txt
chmod 600 file.txt
ls -l file.txt
```

```text
-rw-r----- 1 root root 7 Dec 12 19:27 file.txt
-rw------- 1 root root 7 Dec 12 19:27 file.txt
```

Line by line: the first field is type plus nine mode bits: owner `rw-`, group `r--`, other `---`. `640` means owner read and write, group read, other nothing. Changing to `600` removed the group's read permission.

### Symbolic changes

```bash
chmod u+x,g-w,o=r file.txt
stat -c '%A %a %n' file.txt
```

```text
-rwx---r-- 704 file.txt
```

Line by line: `u+x` added execute for the owner, `g-w` removed group write, `o=r` set other to read only. The result, `704`, shows how symbolic edits compose into an octal value.

## Files and configuration

| Path | Purpose |
|---|---|
| file mode | Stored in the inode, changed by `chmod` |
| `/etc/fstab` mount options | `noexec`, `nosuid`, `ro` override the mode |
| ACLs | Extend the mode when present, shown by `+` |

## Guided walkthrough

1. Create a file and set a known mode.

   ```bash
   echo secret > /tmp/perm.txt; chmod 640 /tmp/perm.txt; ls -l /tmp/perm.txt
   ```

2. Remove read for the group and confirm.

   ```bash
   chmod g-r /tmp/perm.txt; ls -l /tmp/perm.txt
   ```

3. Make a script executable and explain why it still needs read.

   ```bash
   printf '#!/bin/sh\necho hi\n' > /tmp/hi.sh; chmod 700 /tmp/hi.sh; /tmp/hi.sh
   chmod 100 /tmp/hi.sh; /tmp/hi.sh 2>&1 | head -2
   ```

4. Check whether the filesystem forbids execution.

   ```bash
   findmnt -no OPTIONS -T /tmp
   ```

## Common mistakes

### `Permission denied` on a readable file

Cause: a directory in the path denies execute (traversal), or the filesystem is mounted `noexec`.

Fix: check every directory in the path with `namei -l`, and check mount options.

### `chmod 777` used as a fix

Cause: it appears to solve access problems.

Fix: it grants write to every user. Set the specific group and mode instead; 640 or 660 for data, 750 for directories.

### A script runs for root but not for the user

Cause: root bypasses read checks; the user needs read on the script as well as execute.

Fix: `chmod 750` and check group ownership.

## Security notes

- World-writable files allow any local user to change behaviour, including configuration that root later reads.
- Execute plus write on a file owned by root is a privilege escalation path if any privileged process runs it.
- `noexec` on `/tmp` and `/home` is a common hardening measure precisely because users can write there.
- Capabilities (lesson 05.10) grant one privilege without SUID; prefer them.

## Who uses this

- System administrators: the first check in most access complaints.
- DevOps engineers: deployment artefacts need the right mode, not the widest one.
- Network engineers: device configuration files follow the same model.
- Security practitioners: world-writable files are a standard finding.
- Support staff: "can you open this" splits into file and directory questions.

## Debian and RHEL differences

| Item | Debian family | RHEL family |
|---|---|---|
| Default umask | 022 | 022 |
| Home directory mode | 755 | 700 |
| `useradd` creates home | only with `-m` | only with `-m` |

## Exercises

**Beginner.** Set a file to 640, then 604, and explain the difference in one sentence.

**Intermediate.** Create a script with mode 711 and explain why a user who is not the owner cannot run it.

**Challenge.** A file is mode 644 in a directory mode 700 owned by another user. Explain what a third user can and cannot do, and which check you would run first.

## Knowledge check

1. What do r, w and x mean on a regular file?
2. Why does write permission allow truncation without read?
3. Why does a script need read as well as execute?
4. What overrides the mode bits?
5. Why is `chmod 777` a bad fix?

## Summary and further reading

On a file, r reads, w changes, x runs. Write implies truncation, scripts need read, and mount options can forbid execution regardless of mode. Check the path and the mount before changing permissions.

- `man 1 chmod`, `man 7 inode`
- `man 5 fstab` for `noexec`, `nosuid`, `ro`

## Navigation

Previous: [Module 04 overview](../04-users-and-groups/README.md)
Next: [rwx on directories](02-rwx-on-directories.md)
Module: [Module 05 overview](README.md)
