---
title: /etc/shadow and password hashing
module: 04
lesson: 03
difficulty: beginner
time: 25 minutes
prerequisites: [04-02]
---

# /etc/shadow and password hashing

| | |
|---|---|
| Difficulty | Beginner |
| Estimated time | 25 minutes |
| Prerequisites | Lesson 04.02 |

## What you will be able to do

- Read the nine fields of a shadow record.
- Explain what a password hash is and why the file is restricted.
- Recognise locked, disabled and empty passwords.
- Read the ageing fields and relate them to `chage` output.

## Why it matters

Every incident involving stolen credentials starts with a hash an attacker could read. Keeping hashes in a root-only file, and knowing which values mean "locked" rather than "no password", is fundamental.

The ageing fields are how an organisation enforces rotation, and how an auditor decides whether an account is dormant.

## In plain language

The shadow file is the locked drawer where the actual password checks live. `/etc/passwd` says who exists; `/etc/shadow` says how they prove it, and when they must prove it again.

## Technically

Nine colon-separated fields:

| # | Field | Meaning |
|---|---|---|
| 1 | name | Login name |
| 2 | hash | The password hash, or a lock marker |
| 3 | last change | Days since 1 January 1970 the password last changed |
| 4 | min | Minimum days between changes |
| 5 | max | Maximum days before a change is required |
| 6 | warn | Days of warning before expiry |
| 7 | inactive | Days after expiry before the account is disabled |
| 8 | expire | Account expiry date in days since the epoch |
| 9 | reserved | Unused |

Field 2 markers matter:

| Value | Meaning |
|---|---|
| `$y$...` | yescrypt hash (default on Ubuntu 24.04 and later) |
| `$6$...` | SHA-512 crypt |
| `$2b$...` | bcrypt |
| `!` or `!!` | Locked: no password can match |
| `*` | No password hashing possible; commonly a service account |
| empty | No password required, which is almost always wrong |

A hash is not encryption: it cannot be reversed, only guessed. Its cost is set by the algorithm and its parameters, which is why yescrypt replaced SHA-512 for new passwords.

## Diagram

```mermaid
flowchart LR
    L["alice:$y$...:20435:0:99999:7:::"] --> N[name]
    L --> H[hash or lock marker]
    L --> D[last change in days]
    L --> M[min, max, warn]
    L --> I[inactive, expire]
```

Field 3 is a day count, which is why `chage` converts it to a date.

## Commands

### Reading a shadow record safely

```bash
getent shadow alice | cut -d: -f1-2
```

```text
alice:$y$j9T$TRUNCATED
```

Line by line: the name, then the hash. The hash body is truncated here deliberately: this lesson was written by creating a throwaway account in a container, and publishing even a lab hash invites pointless attempts. The prefix `$y$j9T$` identifies yescrypt with its parameters.

### Locking and unlocking

```bash
passwd -l alice
getent shadow alice | cut -d: -f1-2
passwd -u alice
```

```text
alice:!$y$j9T$TRUNCATED
passwd: password changed.
```

Line by line: locking prefixes the hash with `!`, which makes it impossible to match while keeping the original hash so the account can be unlocked. Unlocking removes the `!` and reports success. On some systems `passwd -u` refuses to unlock an account whose hash is empty, which is a safety feature.

### Ageing with chage

```bash
chage -l alice
```

```text
Last password change					: Dec 12, 2026
Password expires					: never
Password inactive					: never
Account expires						: never
Minimum number of days between password change		: 0
Maximum number of days between password change		: 99999
Number of days of warning before password expires	: 7
```

Line by line: `99999` means no maximum, the default from `/etc/login.defs`. After `chage -M 90 -W 7 alice`, the expiry becomes `Mar 12, 2027`, ninety days after the change, with seven days of warning.

## Files and configuration

| File | Purpose |
|---|---|
| `/etc/shadow` | Hashes and ageing, mode 640, root:shadow or root:root |
| `/etc/login.defs` | Defaults: `PASS_MAX_DAYS`, `PASS_WARN_AGE`, `ENCRYPT_METHOD` |
| `/etc/pam.d/common-password` or `system-auth` | Which hashing algorithm PAM uses when changing |
| `/etc/shadow-` | Backup written by the shadow tools |

## Guided walkthrough

1. Confirm the file is not readable by a normal user.

   ```bash
   ls -l /etc/shadow
   ```

2. Read one record's first two fields, as root.

   ```bash
   sudo getent shadow root | cut -d: -f1-2
   ```

3. Read the ageing fields in human terms.

   ```bash
   sudo chage -l "$(id -un)"
   ```

4. Set a maximum age and watch the expiry change.

   ```bash
   sudo chage -M 90 -W 7 alice; sudo chage -l alice | head -2
   ```

5. Lock and unlock a throwaway account, confirming the `!`.

   ```bash
   sudo passwd -l alice; sudo getent shadow alice | cut -d: -f2 | cut -c1-3
   sudo passwd -u alice
   ```

## Common mistakes

### `passwd: Authentication token manipulation error`

Cause: editing `/etc/shadow` by hand left a malformed record, or the file is immutable.

Fix: check the record's field count with `awk -F: 'NF != 9' /etc/shadow`, and check `lsattr /etc/shadow`.

### An account is "locked" but still works

Cause: `passwd -l` locks the password, not the account; SSH keys or `su` from root still work.

Fix: to disable the account, also set the shell to nologin or expire the account with `chage -E 0`.

### Hashes use an old algorithm

Cause: the hash was created before a policy change; existing hashes are not rewritten automatically.

Fix: authenticate and change the password, or force a change with `chage -d 0`. Check `ENCRYPT_METHOD` in `login.defs`.

## Security notes

- A readable hash is a crackable hash. Keep `/etc/shadow` at 640 or stricter, owned by root.
- `!` and `*` are safe markers; an empty field means no password is required, which is a critical finding.
- Password hashing does not protect against weak passwords; yescrypt raises the cost per guess, not the entropy.
- Backups of `/etc/shadow` are as sensitive as the original; encrypt them.
- Never paste real hashes into tickets, chat or lessons.

## Who uses this

- System administrators: locking accounts and enforcing ageing.
- DevOps engineers: base images with empty-password accounts are a common defect.
- Network engineers: directory services store equivalents of these fields.
- Security practitioners: hash extraction and offline cracking are standard post-exploitation.
- Support staff: "account locked" needs the difference between password lock and account expiry.

## Debian and RHEL differences

| Item | Debian family | RHEL family |
|---|---|---|
| Default hash | yescrypt | yescrypt on RHEL 10 |
| PAM password file | `/etc/pam.d/common-password` | `/etc/pam.d/system-auth` and `password-auth` |
| Ageing defaults | `/etc/login.defs` | `/etc/login.defs` |
| Backup file | `/etc/shadow-` | `/etc/shadow-` |

## Exercises

**Beginner.** Read the ageing fields of your account and say when the password expires.

**Intermediate.** Lock a throwaway account, prove the marker, then unlock it and prove the hash is intact.

**Challenge.** An auditor reports that an account has a `*` hash and a real shell. Explain what that combination means, what you would check, and what you would change.

## Knowledge check

1. How many fields does a shadow record have, and what is field 3?
2. Why is a hash not encryption?
3. What do `!` and `*` mean in field 2?
4. What does a maximum age of 99999 mean?
5. Why does locking the password not disable the account?

## Summary and further reading

Shadow holds the hash and the ageing clock. `!` locks, `*` means no password, empty means none required, and field 3 is a day count that `chage` translates. Locking a password is not the same as disabling an account.

- `man 5 shadow`, `man 1 chage`, `man 8 passwd`
- yescrypt: <https://www.openwall.com/yescrypt/>

## Navigation

Previous: [/etc/passwd field by field](02-etc-passwd-field-by-field.md)
Next: [/etc/group and /etc/gshadow](04-etc-group-and-etc-gshadow.md)
Module: [Module 04 overview](README.md)
