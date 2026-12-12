---
title: chmod, chown and chgrp
module: 05
lesson: 04
difficulty: beginner
time: 20 minutes
prerequisites: [05-03]
---

# chmod, chown and chgrp

| | |
|---|---|
| Difficulty | Beginner |
| Estimated time | 20 minutes |
| Prerequisites | Lesson 05.03 |

## What you will be able to do

- Change ownership and group without losing track of what you changed.
- Predict what happens to symlinks, and why `-h` exists.
- Recursively fix ownership with `find` rather than `chown -R`.
- Explain why changing owner clears the SUID and SGID bits.

## Why it matters

A web root is copied with `cp -a` and keeps the original owner; the site breaks. A backup restore leaves files owned by a numeric UID; the application cannot write. Ownership problems look like permission problems and are fixed differently.

Recursive `chown` on a directory someone else controls is also a known privilege-escalation route: follow a symlink and you change ownership of a file outside the tree.

## In plain language

`chmod` changes what may be done. `chown` changes who owns it. `chgrp` changes which group owns it.

Ownership is the first thing checked, so it overrides permissions: the owner's bits apply even if the group bits are more generous.

## Technically

`chown user:group path` sets both; `chown user` sets the user and leaves the group; `chown :group` sets only the group. Only root may give a file to another user; the owner may change the group, but only to a group they belong to.

By default `chown` follows symbolic links, changing the target. `-h` changes the link itself, which is what you want when repairing a tree. `-R` recurses and, without `-h`, follows links found inside it.

On Linux, changing the owner of a file clears its SUID and SGID bits, a safety measure: a SUID binary given to another user cannot be used to escalate.

## Diagram

```mermaid
flowchart LR
    C[chown -R] --> F{Follows symlinks?}
    F -->|yes, default| T[Changes target outside the tree]
    F -->|with -h| L[Changes the link only]
    T --> R[Unexpected ownership change]
```

The default is convenient and occasionally dangerous.

## Commands

### chown

```bash
chown alice:dev file.txt
ls -l file.txt
```

```text
-rwx---r-- 1 alice dev 7 Dec 12 19:27 file.txt
```

Line by line: owner `alice`, group `dev`, mode unchanged. Ownership changed; permissions did not, so the file's meaning changed for every user.

### chgrp

```bash
chgrp dev /srv/lab/dir
ls -ld /srv/lab/dir
```

Line by line: sets the group only. Useful when ownership stays with the service account but the group must be the team.

### Safe recursion

```bash
find /srv/app -xdev -exec chown app:app {} +
find /srv/app -xdev -type d -exec chmod 755 {} +
```

Line by line: `find` scopes the change to a tree, `-xdev` stops at the filesystem boundary, and separate commands handle directories and files. `chown -R` would also follow links inside the tree on some systems and cross into mounted filesystems.

## Files and configuration

| Option | Effect |
|---|---|
| `-R` | Recurse |
| `-h` | Affect symlinks, not targets |
| `--reference=<file>` | Copy owner and group from another file |
| `-v` | Report each change |
| `--from=<old>` | Only change if currently owned by `old` |

## Guided walkthrough

1. Change owner and group, then read the result.

   ```bash
   sudo chown nobody:nogroup /tmp/demo.txt 2>/dev/null || (touch /tmp/demo.txt; sudo chown nobody:nogroup /tmp/demo.txt)
   ls -l /tmp/demo.txt
   ```

2. Show that a symlink is followed by default.

   ```bash
   touch /tmp/target; ln -sf /tmp/target /tmp/link
   sudo chown nobody /tmp/link; ls -l /tmp/target /tmp/link
   ```

3. Change the link itself with `-h`.

   ```bash
   sudo chown -h nobody /tmp/link; ls -l /tmp/link
   ```

4. Repair a tree with `find`.

   ```bash
   sudo find /srv/lab -xdev -exec chown root:root {} +; ls -ln /srv/lab | head -3
   ```

## Common mistakes

### `chown: changing ownership: Operation not permitted`

Cause: a non-root user trying to give a file to someone else.

Fix: root does it; or the user changes the group to one they belong to.

### `chown -R` changed a mounted filesystem

Cause: the tree contained a mount point.

Fix: `-xdev` with `find`, and check `findmnt` first.

### SUID stopped working after a copy

Cause: `cp` without `-p` dropped the bits, or `chown` cleared them.

Fix: re-apply `chmod u+s` deliberately, and verify with `ls -l`.

### A symlink's target changed unexpectedly

Cause: `chown` followed the link.

Fix: `-h`, and prefer `find -type l` to audit links before a recursive change.

## Security notes

- `chown -R` on a directory an attacker can write allows them to plant a symlink and redirect the change.
- Changing owner clears SUID/SGID on Linux; do not be surprised when a privileged binary stops working.
- Files owned by a numeric UID with no account are a sign of a deleted user; audit with `find / -nouser`.
- Web roots and upload directories owned by the web user are a compromise risk if writable and executable.

## Who uses this

- System administrators: restores, migrations and web roots.
- DevOps engineers: containers write as a UID that must match the volume.
- Network engineers: configuration directories on appliances.
- Security practitioners: symlink-following owner changes are a classic escalation.
- Support staff: "the app cannot write" is usually ownership plus group.

## Debian and RHEL differences

| Item | Debian family | RHEL family |
|---|---|---|
| Default group of new files | user's primary group | user's primary group |
| `chown` symlink default | follows | follows |
| `find -nouser` | supported | supported |

## Exercises

**Beginner.** Change a file's group to one you belong to, and prove the mode is unchanged.

**Intermediate.** Show, with a symlink, the difference between `chown` and `chown -h`.

**Challenge.** A web root contains files owned by root and directories owned by www-data. Write the commands to normalise it safely and explain each exclusion.

## Knowledge check

1. What does `chown user:group` set?
2. Who may change ownership to another user?
3. What does `-h` change?
4. Why does `chown` clear SUID?
5. Why prefer `find ... -exec chown` to `chown -R`?

## Summary and further reading

`chmod` decides what, `chown` decides who. Ownership overrides mode, symlinks are followed unless told otherwise, and recursive changes belong to `find` with `-xdev`.

- `man 1 chown`, `man 2 chown`, `man 1 chgrp`
- `man 1 find` for `-nouser` and `-xdev`

## Navigation

Previous: [Symbolic and numeric modes](03-symbolic-and-numeric-modes.md)
Next: [umask and default permissions](05-umask-and-default-permissions.md)
Module: [Module 05 overview](README.md)
