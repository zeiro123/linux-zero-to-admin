---
title: The sticky bit
module: 05
lesson: 08
difficulty: beginner
time: 15 minutes
prerequisites: [05-07]
---

# The sticky bit

| | |
|---|---|
| Difficulty | Beginner |
| Estimated time | 15 minutes |
| Prerequisites | Lesson 05.07 |

## What you will be able to do

- Explain what the sticky bit adds to a world-writable directory.
- State exactly who may delete a file in such a directory.
- Set the bit and prove the protection.
- Recognise the directories where it is mandatory.

## Why it matters

`/tmp` is world-writable by design: every program needs scratch space. Without the sticky bit, any user could delete any other user's temporary files, including a socket or lock file that a service depends on.

The bit is the difference between a shared workspace and a demolition derby.

## In plain language

In a sticky directory, you may delete your own files but not someone else's, even though the directory is writable by everyone.

The directory says "everyone may add", the bit says "nobody may remove what is not theirs".

## Technically

Write permission on a directory normally allows deleting any entry, regardless of the file's own mode. The sticky bit restricts deletion to the file's owner, the directory's owner, and root.

It appears as `t` in the other's execute position, or `T` if execute is not set for others. The numeric form is `1xxx`: `1777` is the standard `/tmp` mode.

## Diagram

```mermaid
flowchart LR
    B[bob deletes alice.txt] --> W{directory writable?}
    W -->|yes| S{sticky set?}
    S -->|yes| O{is bob the file owner?}
    O -->|no| D[Operation not permitted]
    O -->|yes| K[Deleted]
```

Writability gets you to the directory; ownership decides the deletion.

## Commands

### The proof

```bash
ls -ld /tmp
mkdir -p /srv/shared && chmod 1777 /srv/shared
su - alice -c 'echo a > /srv/shared/alice.txt'
su - bob -c 'rm -f /srv/shared/alice.txt'
su - bob -c 'echo b > /srv/shared/bob.txt; rm -f /srv/shared/bob.txt && echo "bob removed his own"'
```

```text
drwxrwxrwt 1 root root 4096 Dec 12 19:27 /tmp
rm: cannot remove '/srv/shared/alice.txt': Operation not permitted
bob removed his own
```

Line by line: `/tmp` shows `t` in the last position. bob's attempt on alice's file fails with "Operation not permitted", which is the kernel enforcing the bit. bob's own file is removed without complaint.

### Setting and clearing

```bash
chmod +t /srv/shared
chmod 1777 /srv/shared
chmod -t /srv/shared
```

Line by line: `+t` and `1777` are equivalent; `-t` removes it, which turns a shared directory into one where any user may delete any file.

## Files and configuration

| Mode | Meaning |
|---|---|
| `1777` | world-writable, sticky: `/tmp` |
| `3770` | SGID plus sticky: shared team directory |
| `+t` | symbolic form |
| `t` versus `T` | execute bit present or not |

## Guided walkthrough

1. Check the mode of `/tmp` and explain the `t`.

   ```bash
   ls -ld /tmp
   ```

2. Build a sticky directory and prove the behaviour as two users.

   ```bash
   sudo mkdir -p /srv/sticky; sudo chmod 1777 /srv/sticky
   sudo -u nobody touch /srv/sticky/one.txt
   sudo -u daemon rm -f /srv/sticky/one.txt 2>&1 | head -2
   ```

3. Remove the bit and repeat; the deletion should now succeed.

   ```bash
   sudo chmod 0777 /srv/sticky; sudo -u daemon rm -f /srv/sticky/one.txt && echo "deleted without sticky"
   ```

## Common mistakes

### A shared directory loses files between users

Cause: mode 777 without the sticky bit.

Fix: `chmod +t`, and prefer `3770` with a group rather than world-writable.

### `t` does not protect a directory's subdirectories

Cause: the bit protects entries in that directory only.

Fix: set it on each shared directory, or use a group-writable `3770` layout.

### A service cannot clean its own temp files

Cause: the files were created by another user, and the service is not root.

Fix: each service should use its own private temporary directory (`PrivateTmp=` in systemd).

## Security notes

- Without sticky, any user can replace a file another user's process will execute or read: a classic attack.
- `/tmp` and `/var/tmp` should always be `1777`, and often mounted with `nosuid` and `nodev`.
- systemd's `PrivateTmp=true` gives a service its own `/tmp`, which is stronger than the sticky bit.
- Sticky does not stop reading: file modes still apply.

## Who uses this

- System administrators: `/tmp` health and shared directories.
- DevOps engineers: containers and services with private temp directories.
- Network engineers: appliance file areas.
- Security practitioners: a 777 directory without `t` is a finding.
- Support staff: "my temp files keep disappearing" is this bit.

## Debian and RHEL differences

| Item | Debian family | RHEL family |
|---|---|---|
| `/tmp` mode | 1777 | 1777 |
| `/var/tmp` mode | 1777 | 1777 |
| systemd `PrivateTmp` | available | available |

## Exercises

**Beginner.** Read the mode of `/tmp` and explain every character.

**Intermediate.** Demonstrate that a user can delete their own file but not another's in a sticky directory.

**Challenge.** A team of five needs to share files and delete only their own. Write the mode, the group setup and the reasoning for each bit.

## Knowledge check

1. What does the sticky bit add to a writable directory?
2. Who may delete a file in a sticky directory?
3. How does it appear in a listing?
4. What is the octal form?
5. What protects a service's temp files better than sticky?

## Summary and further reading

The sticky bit restricts deletion in a writable directory to the file's owner, the directory's owner and root. `/tmp` is the canonical example; shared team directories often want `3770`.

- `man 1 chmod`, `man 7 inode`
- `man 5 systemd.exec` for `PrivateTmp`

## Navigation

Previous: [SGID and directory inheritance](07-sgid-and-directory-inheritance.md)
Next: [Access control lists](09-access-control-lists.md)
Module: [Module 05 overview](README.md)
