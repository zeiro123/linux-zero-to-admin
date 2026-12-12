---
title: useradd, usermod, userdel and adduser
module: 04
lesson: 06
difficulty: beginner
time: 25 minutes
prerequisites: [04-05]
---

# useradd, usermod, userdel and adduser

| | |
|---|---|
| Difficulty | Beginner |
| Estimated time | 25 minutes |
| Prerequisites | Lesson 04.05 |

## What you will be able to do

- Create an account with a home, a shell, a group and a comment in one command.
- Modify membership and attributes without losing anything.
- Delete an account and know exactly what is and is not removed.
- Choose between `useradd` and `adduser` and explain the trade-off.

## Why it matters

`useradd` is the low-level tool that scripts use, and it applies defaults that surprise people: no home, `/bin/sh`, no password. `adduser` is the interactive wrapper that asks questions and does the sensible thing.

Most account incidents come from one of two commands: `usermod -G` instead of `-aG`, and `userdel` without deciding what to do with the home directory.

## In plain language

`useradd` is the engine. `adduser` is the assistant that asks you the questions and then uses the engine.

For one account, the assistant is faster. For a hundred, the engine in a script.

## Technically

`useradd -m -u 2001 -g devs -s /bin/bash -c "Alice Anderson" alice` creates the account, the home from `/etc/skel`, and the record in `/etc/passwd`. The password is set separately with `passwd` or `chpasswd`.

`usermod` changes attributes: `-aG` appends groups, `-g` changes the primary, `-s` the shell, `-L` locks, `-e` sets an expiry date.

`userdel` removes the record; `-r` also removes the home and mail spool. It does not remove files owned by the user elsewhere on the system, which is why deleted accounts leave orphans.

`adduser` (Debian) wraps these with prompts, creates a personal group and a home, and sets the shell from `/etc/adduser.conf`. On the RHEL family the equivalent is `useradd` plus `passwd`, or `adduser` which is a symlink to `useradd`.

## Diagram

```mermaid
flowchart LR
    A[adduser alice] -->|asks questions| U[useradd -m -s ...]
    U --> P["/etc/passwd"]
    U --> S["/etc/shadow"]
    U --> H["/home/alice"]
    D[userdel -r alice] -->|removes| P
    D -->|removes| H
    D -.->|leaves| O[files owned elsewhere]
```

Deletion is symmetric only for what the tool knows about.

## Commands

### Creating

```bash
groupadd -g 2000 devs
useradd -m -u 2001 -g devs -s /bin/bash -c "Alice Anderson" alice
echo 'alice:LabPassw0rd!' | chpasswd
getent passwd alice
```

```text
alice:x:2001:2000:Alice Anderson:/home/alice:/bin/bash
```

Line by line: `-m` created the home from the skeleton, `-u` fixed the UID so it matches other systems, `-g` set the primary group, `-s` the shell, `-c` the comment. `chpasswd` set the password non-interactively, which is how provisioning scripts do it.

### Modifying

```bash
usermod -aG sudo alice
id alice
```

```text
uid=2001(alice) gid=2000(devs) groups=2000(devs),27(sudo)
```

Line by line: `-aG` appended `sudo` without removing `devs`. Without the `a`, the supplementary list would be replaced by `sudo` alone, silently removing the other group.

### Deleting

```bash
userdel -r alice
```

```text
userdel: alice mail spool (/var/mail/alice) not found
```

Line by line: the warning is harmless here because mail spool creation was disabled. The home was removed; files owned by alice elsewhere remain, with a UID that no longer resolves to a name.

## Files and configuration

| Path | Purpose |
|---|---|
| `/etc/default/useradd` | Defaults for `useradd` |
| `/etc/adduser.conf` | Defaults for `adduser` on Debian family |
| `/etc/skel` | Files copied into a new home |
| `/var/mail/<user>` | Mail spool, where enabled |

## Guided walkthrough

1. Create a throwaway account with every explicit attribute.

   ```bash
   sudo groupadd -g 2100 labgrp
   sudo useradd -m -u 2101 -g labgrp -s /bin/bash -c "Lab User" labuser
   getent passwd labuser
   ```

2. Give it a password non-interactively, then lock and unlock it.

   ```bash
   echo 'labuser:LabPassw0rd!' | sudo chpasswd
   sudo passwd -l labuser; sudo passwd -u labuser
   ```

3. Add a supplementary group correctly.

   ```bash
   sudo usermod -aG sudo labuser; id labuser
   ```

4. Change the shell and confirm.

   ```bash
   sudo usermod -s /bin/sh labuser; getent passwd labuser | cut -d: -f7
   ```

5. Delete with the home and confirm what remains.

   ```bash
   sudo userdel -r labuser; id labuser; ls /home | grep labuser || echo "home removed"
   sudo groupdel labgrp
   ```

## Common mistakes

### `usermod -G` removed the user's other groups

Cause: `-G` replaces the list.

Fix: always `-aG`. Check with `id` afterwards.

### The home was not created

Cause: `useradd` without `-m` and `CREATE_HOME` unset.

Fix: `-m`, or set `CREATE_HOME yes`.

### Files with a numeric owner after deletion

Cause: `userdel` removed the account but not files outside the home.

Fix: find them with `find / -uid <uid> -print` before deleting, and decide ownership in advance.

### `userdel` refuses because the user is logged in

Cause: a process still runs as that user.

Fix: stop the process or service first; do not force it while sessions are active.

## Security notes

- Provisioning with `chpasswd` puts the password in a pipeline; prefer a hash generated elsewhere, or a temporary password with forced change (`chage -d 0`).
- `usermod -aG docker` is root-equivalent; treat it as a privileged change.
- Deleting an account does not revoke SSH keys in other homes, database grants or application tokens. Offboarding is a checklist, not a command.
- A UID reused for a new account inherits ownership of the old account's remaining files.

## Who uses this

- System administrators: the core of onboarding and offboarding.
- DevOps engineers: account provisioning in images and configuration management.
- Network engineers: local accounts on appliances follow the same model.
- Security practitioners: orphaned files and reused UIDs are findings.
- Support staff: "create an account like mine" is a specification, not a command.

## Debian and RHEL differences

| Item | Debian family | RHEL family |
|---|---|---|
| Interactive tool | `adduser` | `adduser` is `useradd` |
| Default shell | `/bin/bash` via `adduser.conf` | `/bin/bash` via `/etc/default/useradd` |
| Personal group | Created by `adduser` | Created with `USERGROUPS_ENAB` |

## Exercises

**Beginner.** Create a throwaway user with home, shell and comment, prove the record, then delete it.

**Intermediate.** Show the difference between `usermod -G` and `usermod -aG` on a user with two groups.

**Challenge.** Write the offboarding checklist for a departing administrator: account, groups, keys, tokens, cron jobs, files with numeric ownership, and evidence for each step.

## Knowledge check

1. What does `-m` add to `useradd`?
2. Why does `-aG` matter?
3. What does `userdel -r` remove, and what does it leave?
4. When is `adduser` the better tool?
5. Why is a reused UID dangerous?

## Summary and further reading

`useradd` creates with explicit attributes; `usermod -aG` appends safely; `userdel -r` removes the record and home but not ownership elsewhere. `adduser` is a friendly wrapper, not a different model.

- `man 8 useradd`, `man 8 usermod`, `man 8 userdel`, `man 8 adduser`
- `man 5 adduser.conf`

## Navigation

Previous: ["/etc/skel, login.defs and defaults"](05-etc-skel-login-defs-and-defaults.md)
Next: [passwd, chage and password ageing](07-passwd-chage-and-password-ageing.md)
Module: [Module 04 overview](README.md)
