---
title: /etc/passwd field by field
module: 04
lesson: 02
difficulty: beginner
time: 25 minutes
prerequisites: [04-01]
---

# /etc/passwd field by field

| | |
|---|---|
| Difficulty | Beginner |
| Estimated time | 25 minutes |
| Prerequisites | Lesson 04.01 |

## What you will be able to do

- Name all seven fields of an account record and what each controls.
- Explain why the file is world-readable even though it holds identity data.
- Add an account by hand and say what breaks if a field is wrong.
- Find accounts with shells, without homes, or with duplicate UIDs.

## Why it matters

An account with an empty home directory, a wrong shell or a duplicate UID produces errors that look unrelated: a service cannot find its files, a user cannot log in, a cron job runs as the wrong person. All three are visible in one careful read of the record.

Automated audits start here, and so do most "why can this user do that" investigations.

## In plain language

Each line in `/etc/passwd` is one person or service, written as seven facts separated by colons.

The file is a card index. It says who exists, what number they are, where their files live and what shell they get.

## Technically

The seven fields, in order:

| # | Field | Meaning |
|---|---|---|
| 1 | `name` | Login name, case-sensitive, no colons |
| 2 | `password` | Historically the hash; now almost always `x`, with the hash in `/etc/shadow` |
| 3 | `UID` | Numeric user id |
| 4 | `GID` | Primary group id |
| 5 | `GECOS` | Free-text comment: full name, room, phone; used by `chfn` |
| 6 | `home` | Home directory path |
| 7 | `shell` | Login shell, must appear in `/etc/shells` for `chsh` |

The `x` in field 2 is why the file can be world-readable: the hash was moved to `/etc/shadow`, which only privileged programs can read. Older systems with a real hash in field 2 are readable by every user, which is why the shift happened.

`getent passwd` returns records from the name service, which may include directory-server accounts that are not in this file at all.

## Diagram

```mermaid
flowchart LR
    L["alice:x:2001:2000:Alice Anderson:/home/alice:/bin/bash"] --> A[name]
    L --> B[x: hash elsewhere]
    L --> C[UID 2001]
    L --> D[GID 2000]
    L --> E[comment]
    L --> F[home]
    L --> G[shell]
```

Seven colon-separated fields, in a fixed order.

## Commands

### Reading records

```bash
getent passwd alice
```

```text
alice:x:2001:2000:Alice Anderson:/home/alice:/bin/bash
```

Line by line: name `alice`, password placeholder `x`, UID 2001, primary GID 2000 (`devs`), comment `Alice Anderson`, home `/home/alice`, shell `/bin/bash`. The comment contains a space, which is allowed; the field separator is the colon.

### Extracting fields

```bash
awk -F: '{print $1, $3, $7}' /etc/passwd | head -5
```

Line by line: name, UID and shell, one line per account. `-F:` sets the separator to a colon, because this file uses colons rather than whitespace.

### Auditing

```bash
awk -F: '$3 == 0 {print $1}' /etc/passwd
awk -F: '$3 >= 1000 && $3 < 2000 {print $1, $3}' /etc/passwd
```

Line by line: the first lists every account with UID 0, which should be root alone. The second lists regular users in the standard range; the capture container printed `ubuntu 1000`.

## Files and configuration

| File | Relationship |
|---|---|
| `/etc/passwd` | The records themselves |
| `/etc/shadow` | Hashes and ageing, readable only by root |
| `/etc/group` | Groups referenced by field 4 |
| `/etc/login.defs` | Ranges and defaults used when creating accounts |
| `/etc/skel` | Files copied into a new home directory |

## Guided walkthrough

1. Read your own record.

   ```bash
   getent passwd "$(id -un)"
   ```

2. Split it into fields.

   ```bash
   getent passwd "$(id -un)" | tr ':' '\n' | nl
   ```

3. Find accounts with nologin shells.

   ```bash
   awk -F: '$7 ~ /nologin/ {print $1}' /etc/passwd | head -5
   ```

4. Check for duplicate UIDs.

   ```bash
   awk -F: '{print $3}' /etc/passwd | sort | uniq -d
   ```

5. Confirm a home directory exists for each regular user.

   ```bash
   awk -F: '$3 >= 1000 && $3 < 2000 {print $1, $6}' /etc/passwd
   ```

## Common mistakes

### Editing `/etc/passwd` by hand and breaking login

Cause: a missing field, a colon in the comment, or a shell that does not exist.

Fix: use `useradd`, `usermod` and `vipw`. `vipw` locks the file and checks syntax on save.

### `chsh: shell not listed in /etc/shells`

Cause: the requested shell is not registered.

Fix: add it to `/etc/shells` deliberately, or use a shell that is listed.

### A user cannot log in but the password is right

Cause: the account's shell is `nologin`, or its home directory is missing or unreadable.

Fix: check field 6 and 7, then test with `su - user`.

## Security notes

- An account with UID 0 and a shell is a second root; audit regularly.
- A real hash in field 2 means every local user can read it and attempt offline cracking.
- `nologin` is a shell, not a lock: if the password is set, SSH can still run commands in some configurations unless the shell is enforced.
- Accounts with no password (`field 2` empty in shadow) are open doors; check for `*` or `!` instead.

## Who uses this

- System administrators: the first file read when an account misbehaves.
- DevOps engineers: containers and images bake in accounts; UID mismatches break mounts.
- Network engineers: directory services feed the same fields through the name service.
- Security practitioners: UID 0 duplicates and shelled service accounts are findings.
- Support staff: "the user exists but cannot log in" is answered by fields 6 and 7.

## Debian and RHEL differences

| Item | Debian family | RHEL family |
|---|---|---|
| Editing tool | `vipw` | `vipw` |
| System account shells | `/usr/sbin/nologin` | `/sbin/nologin` |
| GECOS default | empty | often the full name from `useradd -c` |

## Exercises

**Beginner.** Write out your own record with each field labelled.

**Intermediate.** List every account whose shell is not a real login shell, and explain what each is for.

**Challenge.** An account has UID 1500, home `/home/deploy` and shell `/usr/sbin/nologin`, but a service runs as it successfully. Explain how that is possible and what would break if you changed the shell.

## Knowledge check

1. What are the seven fields, in order?
2. Why is `/etc/passwd` world-readable?
3. What does `x` in field 2 mean?
4. Which field decides where a user's files live?
5. Why use `vipw` rather than a text editor?

## Summary and further reading

Each line is seven colon-separated facts. Names and shells are convenience; UID, GID, home and shell decide behaviour. Use the account tools, audit for UID 0 and duplicate numbers, and never store hashes in this file.

- `man 5 passwd`, `man 8 vipw`, `man 1 chfn`
- `man 5 nsswitch.conf` for how records are combined

## Navigation

Previous: [UID, GID and the identity model](01-uid-gid-and-the-identity-model.md)
Next: [/etc/shadow and password hashing](03-etc-shadow-and-password-hashing.md)
Module: [Module 04 overview](README.md)
