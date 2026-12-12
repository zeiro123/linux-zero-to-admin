---
title: /etc/group and /etc/gshadow
module: 04
lesson: 04
difficulty: beginner
time: 20 minutes
prerequisites: [04-03]
---

# /etc/group and /etc/gshadow

| | |
|---|---|
| Difficulty | Beginner |
| Estimated time | 20 minutes |
| Prerequisites | Lesson 04.03 |

## What you will be able to do

- Explain primary versus supplementary group membership.
- Read the four fields of a group record and the four of a gshadow record.
- Add and remove members without editing files by hand.
- Predict which group governs access when a user belongs to several.

## Why it matters

Group membership is how access is granted in bulk, and it is silent: nothing tells a user they gained access to a directory. A wrong membership is either an access failure nobody can explain or an unintended grant nobody notices.

The primary group also decides the group ownership of files a user creates, which is why a developer's files sometimes belong to `dev` and sometimes to their personal group.

## In plain language

A group is a list of people who share access. Every user has one primary group, used for new files, and any number of extra groups, all checked when opening a file.

## Technically

`/etc/group` records: `name:password:GID:members`.

- **Primary group**: the GID in `/etc/passwd`, assigned to new files.
- **Supplementary groups**: the member list in `/etc/group`, all considered in access checks.

A process carries all its groups at once; the kernel accepts access if any of them matches the file's group. There is no priority between groups for access, though there is for file creation.

`/etc/gshadow` holds the group password (rarely used) and the administrator list, and is readable only by privileged tools.

## Diagram

```mermaid
flowchart LR
    U["alice: gid 2000 devs"] --> G1[devs: primary]
    U --> G2[sudo: supplementary]
    U --> G3[auditors: supplementary]
    F[file group devs, mode 660] --> C{Any group match?}
    G1 --> C
    G2 --> C
    G3 --> C
```

All groups count at access time; only the primary counts for new files.

## Commands

### Reading groups

```bash
getent group devs
getent group auditors
```

```text
devs:x:2000:
auditors:x:2001:alice
```

Line by line: name, password placeholder, GID, members. `devs` has no supplementary members; `auditors` lists alice. The primary membership of `devs` is not shown here, because it is recorded in `/etc/passwd`.

### Membership commands

```bash
gpasswd -a alice auditors
id alice
gpasswd -d alice auditors
```

```text
Adding user alice to group auditors
uid=2001(alice) gid=2000(devs) groups=2000(devs),27(sudo)
Removing user alice from group auditors
```

Line by line: `gpasswd -a` adds to the supplementary list and prints confirmation; `id` shows the result, and now includes `sudo` from the earlier `usermod -aG`. `-d` removes. Membership changes take effect for new sessions only.

### gshadow

```bash
cut -d: -f1,3,4 /etc/gshadow | grep auditors
```

```text
auditors::alice
```

Line by line: name, empty password field, administrator list. The member list exists in both files; `gshadow` adds the admins who may change membership.

## Files and configuration

| File | Purpose | Mode |
|---|---|---|
| `/etc/group` | Group records and members | 644 |
| `/etc/gshadow` | Group passwords and admins | 640 or 600 |
| `/etc/login.defs` | `GID_MIN`, `GID_MAX`, `USERGROUPS_ENAB` | 644 |

`USERGROUPS_ENAB yes` makes `useradd` create a personal group with the same name as the user, which is why modern systems show `alice:alice` on new accounts.

## Guided walkthrough

1. Read your groups.

   ```bash
   id -Gn; id -Gn | wc -w
   ```

2. Find a group and its members.

   ```bash
   getent group sudo
   ```

3. Add a throwaway user to a group and observe.

   ```bash
   sudo gpasswd -a alice auditors; id alice
   ```

4. Remove and confirm.

   ```bash
   sudo gpasswd -d alice auditors; getent group auditors
   ```

5. List groups with no members, which are often service groups.

   ```bash
   awk -F: '$4 == "" {print $1}' /etc/group | head -5
   ```

## Common mistakes

### Access granted but not working

Cause: the user has not logged in since the membership change.

Fix: log out and back in, or start a new session; `newgrp` changes the current shell's group list for a new group.

### Files created with the wrong group

Cause: the user's primary group differs from the directory's, and SGID is not set on the directory.

Fix: set the primary group with `usermod -g`, or set SGID on the shared directory (lesson 05.07).

### `usermod -G` removed existing groups

Cause: `-G` replaces the supplementary list; `-aG` appends.

Fix: always use `usermod -aG`, which is the single most common account-management mistake.

## Security notes

- Membership of `sudo`, `wheel`, `docker` or `disk` is effectively root. Audit these groups first.
- Group passwords still exist; a shared group password defeats individual accountability.
- Removing a user from a group does not revoke access granted through another group or a file's other-bits.
- `newgrp` authenticates against the group password if one is set, which can be surprising.

## Who uses this

- System administrators: bulk access changes.
- DevOps engineers: container groups must match host volume GIDs.
- Network engineers: directory groups map to the same model.
- Security practitioners: privileged group membership is a primary audit.
- Support staff: "why can they open it" is answered by the group list.

## Debian and RHEL differences

| Item | Debian family | RHEL family |
|---|---|---|
| Admin group | `sudo` | `wheel` |
| User private groups | `USERGROUPS_ENAB yes` | `USERGROUPS_ENAB yes` |
| Membership tool | `gpasswd`, `adduser` | `gpasswd`, `usermod -aG` |

## Exercises

**Beginner.** List your groups as names and as numbers, and identify your primary group.

**Intermediate.** Create a group, add a throwaway user, confirm the membership, then remove it and confirm again.

**Challenge.** A directory is group-owned by `devs` with mode 2770. Explain what the 2 adds, why alice's files are group-owned by `devs`, and what changes if she is removed from the group.

## Knowledge check

1. What are the four fields of `/etc/group`?
2. Where is a user's primary group recorded?
3. Why does `usermod -G` lose groups?
4. What does SGID on a directory do to new files?
5. Which groups are effectively root?

## Summary and further reading

Groups grant access in bulk. All groups count at access time; the primary group decides new files unless SGID overrides it. Use `gpasswd` and `usermod -aG`, and audit privileged groups.

- `man 5 group`, `man 5 gshadow`, `man 8 gpasswd`
- `man 8 usermod`

## Navigation

Previous: [/etc/shadow and password hashing](03-etc-shadow-and-password-hashing.md)
Next: [/etc/skel, login.defs and defaults](05-etc-skel-login-defs-and-defaults.md)
Module: [Module 04 overview](README.md)
