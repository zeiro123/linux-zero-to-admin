---
title: Access control lists
module: 05
lesson: 09
difficulty: intermediate
time: 30 minutes
prerequisites: [05-08]
---

# Access control lists

| | |
|---|---|
| Difficulty | Intermediate |
| Estimated time | 30 minutes |
| Prerequisites | Lesson 05.08 |

## What you will be able to do

- Grant access to one extra user without changing the group or the world bits.
- Read an ACL and explain the mask.
- Set a default ACL so new files inherit it.
- Recognise when an ACL is the wrong solution.

## Why it matters

A single contractor needs write access to one directory. The alternatives are: add them to the group (which grants access everywhere else), change the mode to 777 (which grants access to everyone), or add an ACL entry for that one user.

Only the third is proportionate, and it is invisible in `ls -l` except for a `+`, which is why administrators are surprised by ACLs that someone else created.

## In plain language

The mode bits have three slots: owner, group, everyone. An ACL adds named slots: this user, that group, and a default for new files.

Think of it as extra lines on the guest list, not a change to the list itself.

## Technically

An ACL entry is `type:name:permissions`, for example `user:bob:rw-`. The types are `user`, `group`, `mask` and `other`; an entry without a name applies to the owner or owning group.

The **mask** limits the effective permissions of named users, named groups and the owning group. `getfacl` prints it, and `ls -l` shows the mask in place of the group bits when an ACL exists. That is why a file can look group-readable while the effective rights are narrower.

**Default ACLs** apply only to directories and are inherited by new entries, which is how a shared directory can pre-configure permissions for everything created inside it.

## Diagram

```mermaid
flowchart LR
    F["file 640 plus ACL"] --> U[user::rw-]
    F --> N[user:bob:rw-]
    F --> G[group::r--]
    F --> M[mask::rw-]
    F --> O[other::---]
    M --> E[limits bob to rw-]
```

The mask is the ceiling for everyone named.

## Commands

### Adding an entry

```bash
setfacl -m u:bob:rw file.txt
getfacl -p file.txt
ls -l file.txt
```

```text
# file: file.txt
# owner: alice
# group: dev
user::rw-
user:bob:rw-
group::r--
mask::rw-
other::---
-rw-rw----+ 1 alice dev 7 Dec 12 19:27 file.txt
```

Line by line: the ACL adds bob at `rw-`; the mask was recalculated to allow it; `other` stays `---`. `ls -l` shows the group bits as `rw-` because that position now displays the mask, and the trailing `+` says an ACL exists. Reading `ls` alone would mislead you here.

### Removing and reading the mask

```bash
setfacl -x u:bob file.txt
getfacl -p file.txt | tail -4
```

```text
group::r--
mask::r--
other::---
```

Line by line: the named entry is gone; the mask fell back to `r--`. `-b` removes all ACL entries, `-k` removes only defaults.

### Default ACLs

```bash
setfacl -d -m g:dev:rwx /srv/lab/dir
getfacl -p /srv/lab/dir | tail -5
```

```text
default:group::rwx
default:group:dev:rwx
default:mask::rwx
default:other::r-x
```

Line by line: `-d` writes default entries, which are inherited by new files and directories. A new file inside showed `group:dev:rwx` with `#effective:rw-` because the file's own mask, derived from the creation mode, limited it. Inheritance grants the entry, not necessarily the effective right.

## Files and configuration

| Command | Effect |
|---|---|
| `getfacl -p` | Show ACLs and skip the leading slash |
| `setfacl -m` | Modify entries |
| `setfacl -x` | Remove named entries |
| `setfacl -b` | Remove all ACL entries |
| `setfacl -d -m` | Set default entries on a directory |
| `-R` | Recurse |

## Guided walkthrough

1. Create a file and add one named user.

   ```bash
   touch /tmp/acl.txt; sudo chown alice:dev /tmp/acl.txt; sudo setfacl -m u:bob:rw /tmp/acl.txt
   getfacl -p /tmp/acl.txt
   ```

2. Observe the `+` in the listing and the mask.

   ```bash
   ls -l /tmp/acl.txt
   ```

3. Test the access as bob.

   ```bash
   sudo -u bob sh -c 'echo ok >> /tmp/acl.txt' && echo "bob wrote"
   ```

4. Restrict the mask and see the effective rights change.

   ```bash
   sudo setfacl -m m::r /tmp/acl.txt; getfacl -p /tmp/acl.txt | grep -E 'bob|mask'
   ```

5. Remove the entry.

   ```bash
   sudo setfacl -x u:bob /tmp/acl.txt; ls -l /tmp/acl.txt
   ```

## Common mistakes

### `setfacl: Operation not supported`

Cause: the filesystem is mounted without ACL support, common on some NFS or minimal mounts.

Fix: check `findmnt -no OPTIONS`; remount with `acl` where appropriate.

### The ACL entry has no effect

Cause: the mask is more restrictive than the entry.

Fix: read `getfacl` and look at `mask::`; `setfacl -m m::rw` widens it.

### Copying a file loses the ACL

Cause: `cp` without `-p` or `--preserve=all` does not copy ACLs.

Fix: `cp -a`, `rsync -A`, or `tar --acls`.

### Everyone in the group gained access

Cause: an ACL was used where group membership was intended, or the mask widened.

Fix: review `getfacl` before and after; ACLs are easy to add and easy to forget.

## Security notes

- ACLs are invisible in `ls -l` beyond the `+`; audits must run `getfacl` on sensitive trees.
- Default ACLs propagate quietly to everything created afterwards, which is powerful and easy to over-grant.
- Backups must preserve ACLs, or a restore silently widens access to the mode bits.
- A mask of `rwx` with a named entry can grant more than the mode suggests.

## Who uses this

- System administrators: one-off access without changing groups.
- DevOps engineers: shared volumes with different teams.
- Network engineers: file shares where group design is fixed.
- Security practitioners: invisible grants are a review priority.
- Support staff: "I was given access but it still fails" is often the mask.

## Debian and RHEL differences

| Item | Debian family | RHEL family |
|---|---|---|
| ACL tools | `acl` package | `acl` package |
| Default mount option | `acl` usually enabled | `acl` usually enabled |
| Backup support | `rsync -A`, `tar --acls` | same |

## Exercises

**Beginner.** Grant one user read access to a file with an ACL and show the `+` in the listing.

**Intermediate.** Change the mask and prove that the named user's effective rights change.

**Challenge.** Design a shared directory where three groups have different rights, using default ACLs, and explain what happens to a file created by a user in two of them.

## Knowledge check

1. What does an ACL entry look like?
2. What does the mask control?
3. Why does `ls -l` show the mask in the group position?
4. What is a default ACL for?
5. Why must backups preserve ACLs?

## Summary and further reading

ACLs add named entries under a mask, outside the three-slot model. They are the right answer for one user needing one directory, and a hidden risk everywhere else. Read them with `getfacl`, and preserve them in backups.

- `man 5 acl`, `man 1 setfacl`, `man 1 getfacl`
- `man 1 rsync` for `-A`

## Navigation

Previous: [The sticky bit](08-sticky-bit-and-shared-directories.md)
Next: [File attributes and capabilities](10-file-attributes-and-capabilities.md)
Module: [Module 05 overview](README.md)
