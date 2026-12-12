---
title: UID, GID and the identity model
module: 04
lesson: 01
difficulty: beginner
time: 25 minutes
prerequisites: [03-14]
---

# UID, GID and the identity model

| | |
|---|---|
| Difficulty | Beginner |
| Estimated time | 25 minutes |
| Prerequisites | Module 03 |

## What you will be able to do

- Explain what the kernel checks when a process opens a file.
- Tell the difference between a user name and a numeric identity.
- Identify system accounts and explain why they cannot log in.
- Read `id` output and say exactly what each group is for.

## Why it matters

A file is owned by a number, not a name. Rename a user and the files still belong to the same UID; change a UID and every file silently changes owner. An administrator who thinks in names rather than numbers makes ownership mistakes that look like permission bugs.

When a shared drive shows `1001 1001` instead of a name, the cause is a UID with no entry in the local account database. That is a two-minute diagnosis if you know the model, and an afternoon if you do not.

## In plain language

The kernel does not know that you are "alice". It knows that your process carries a number, and that files carry numbers too.

Names exist for humans. The numbers are what decides access.

## Technically

Every process has a **real UID** (who started it), an **effective UID** (what it is allowed to do), and a **saved UID** (used to regain privilege). It also has a real GID, an effective GID, and a list of **supplementary groups**.

Access checks compare the process's effective UID and groups with the file's owner UID and group GID, then the mode bits.

Accounts fall into two ranges, set by `/etc/login.defs`:

| Range | Purpose | Login shell |
|---|---|---|
| 0 | root | `/bin/bash` |
| 1 to 999 | System and service accounts | usually `/usr/sbin/nologin` |
| 1000 to 60000 | Regular users | a real shell |

Names and numbers are mapped through the **name service switch** (`/etc/nsswitch.conf`), which decides whether to consult local files, LDAP, systemd's user database or something else. `getent` asks that mechanism; reading `/etc/passwd` directly answers only the local part.

## Diagram

```mermaid
flowchart LR
    P[Process: uid 2001, gid 2000, groups 27] --> C{Access check}
    F[File: owner 2001, group 2000, mode 640] --> C
    C -->|uid matches owner| O[Owner bits]
    C -->|group matches| G[Group bits]
    C -->|neither| X[Other bits]
```

Names never enter the decision; only numbers and the group list.

## Commands

### id

```bash
id
id -u
id -g
id -G
```

Output from the capture container, running as root:

```text
uid=0(root) gid=0(root) groups=0(root)
0
0
0
```

Line by line: `uid=0(root)` is the effective identity; `gid=0(root)` the primary group; `groups=0(root)` the supplementary list, which here contains only the primary group. `-u`, `-g` and `-G` print numbers only, which is what scripts should compare; `-un`, `-gn` print names.

### whoami

```bash
whoami
```

```text
root
```

Line by line: the effective user name. It answers a different question from `logname`, which reports the login name even after `su`.

### getent passwd

```bash
getent passwd root
getent passwd daemon
getent passwd nobody
```

```text
root:x:0:0:root:/root:/bin/bash
daemon:x:1:1:daemon:/usr/sbin:/usr/sbin/nologin
nobody:x:65534:65534:nobody:/nonexistent:/usr/sbin/nologin
```

Line by line: three accounts, three purposes. `root` has UID 0 and a real shell. `daemon` is a system account with UID 1 and a nologin shell, so a service can run as a non-root identity that no human can log into. `nobody` at 65534 is the classic unprivileged fallback, deliberately without a home directory.

## Files and configuration

| File | Purpose |
|---|---|
| `/etc/passwd` | Local account records, world-readable |
| `/etc/group` | Local groups |
| `/etc/nsswitch.conf` | Order in which name services are consulted |
| `/etc/login.defs` | UID ranges and password ageing defaults |
| `/etc/shells` | Shells allowed for login |

## Guided walkthrough

1. Print your identity three ways.

   ```bash
   id; whoami; logname 2>/dev/null || echo "no login name"
   ```

2. Confirm the numbers, not the names, for a script.

   ```bash
   id -u; id -g
   ```

3. Look up an account through the name service, not the file.

   ```bash
   getent passwd nobody
   ```

4. Compare a system account with a regular one by shell and home.

   ```bash
   getent passwd daemon; getent passwd "$(id -un)"
   ```

## Common mistakes

### Files show a number instead of an owner

Cause: the UID has no matching entry in the current name service, common with copied files or a mounted volume.

Fix: `getent passwd <number>` to confirm, then create the account with the right UID or change ownership deliberately.

### Deleting and recreating a user changes file ownership

Cause: the new account got a different UID.

Fix: specify the UID with `useradd -u`, and check `find / -uid <old> -print` before deleting.

### Logging in as a system account

Cause: a shell was set to `/bin/bash` on a service account.

Fix: set `/usr/sbin/nologin`; services do not need a shell, and a shell is an entry point.

## Security notes

- UID 0 is all-powerful; any second account with UID 0 is a hidden root. Audit with `awk -F: '$3 == 0' /etc/passwd`.
- Supplementary groups grant access silently; membership in `sudo` or `docker` is effectively root.
- `nobody` must not own files a service writes, or the next service running as `nobody` can modify them.
- Name service order matters: an LDAP entry can override a local one if `nsswitch.conf` says so.

## Who uses this

- System administrators: ownership problems are usually identity problems.
- DevOps engineers: container UIDs must match volume ownership or mounts fail.
- Network engineers: NFS and SMB map identities across systems.
- Security practitioners: UID 0 duplicates and group membership are audit findings.
- Support staff: "the file belongs to nobody" is a real support ticket.

## Debian and RHEL differences

| Item | Debian family | RHEL family |
|---|---|---|
| First regular UID | 1000 | 1000 |
| System UID range | 100 to 999 | 201 to 999 |
| `nologin` path | `/usr/sbin/nologin` | `/sbin/nologin` and `/usr/sbin/nologin` |
| Name service | `nsswitch.conf` | `nsswitch.conf` |

## Exercises

**Beginner.** Record your UID, GID and supplementary groups as numbers, then as names.

**Intermediate.** Find every account on your system with UID 0 and explain what each is for.

**Challenge.** A copied directory shows owners as `1001` and `1002`. Write the three commands that identify or fix the situation, and explain when creating the accounts is the wrong answer.

## Knowledge check

1. Which numbers does the kernel compare for file access?
2. What is the difference between real and effective UID?
3. Why do service accounts have nologin shells?
4. What does `getent` consult that `/etc/passwd` does not?
5. Why is a second UID 0 account dangerous?

## Summary and further reading

Identity is numeric: UID, GID and a group list decide every access check. Names are a convenience supplied by the name service. Learn to read `id` and `getent`, and audit for UID 0 and privileged groups.

- `man 1 id`, `man 5 passwd`, `man 5 nsswitch.conf`
- POSIX user identification: <https://pubs.opengroup.org/onlinepubs/9799919799/basedefs/pwd.h.html>

## Navigation

Previous: [Module 03 overview](../03-text-and-streams/README.md)
Next: [/etc/passwd field by field](02-etc-passwd-field-by-field.md)
Module: [Module 04 overview](README.md)
