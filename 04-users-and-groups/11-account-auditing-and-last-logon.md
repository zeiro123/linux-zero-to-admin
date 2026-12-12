---
title: Account auditing and last logon
module: 04
lesson: 11
difficulty: intermediate
time: 25 minutes
prerequisites: [04-10]
---

# Account auditing and last logon

| | |
|---|---|
| Difficulty | Intermediate |
| Estimated time | 25 minutes |
| Prerequisites | Lesson 04.10 |

## What you will be able to do

- Audit for UID 0 duplicates, empty passwords, shelled service accounts and duplicate UIDs.
- Find accounts that can log in and have never done so.
- Read `who`, `last` and `passwd -S` without being misled by missing files.
- Produce a repeatable account review an auditor would accept.

## Why it matters

Every access review asks the same questions: who exists, who can log in, who has privileged access, and who has not been seen for months. Answered by hand, it takes a day and is wrong. Answered with five commands, it is repeatable and defensible.

The most common findings are boring and dangerous: a second UID 0, a service account with a real shell, an empty password field, and a departed contractor's account still active.

## In plain language

Auditing accounts is checking the guest list against the building: who has keys, who should not, and who has not been seen.

## Technically

Sources:

| Question | Source |
|---|---|
| Who exists | `getent passwd` |
| Who has privileges | `id`, group membership, sudo rules |
| Who can log in | the shell field, account expiry, password status |
| Who has logged in | `last`, `lastlog`, `who`, the journal |

`last` reads `wtmp`, which records sessions; `lastlog` reads per-user last login times; both depend on the files and packages being present, which minimal images often omit. When they are absent, the journal is the fallback.

## Diagram

```mermaid
flowchart LR
    A[getent passwd] --> B{UID 0?}
    A --> C{shell allowed?}
    A --> D{expired?}
    B --> R[Report]
    C --> R
    D --> R
    L[last / journal] --> R
    S[sudo -l, group membership] --> R
```

Four sources, one list to review.

## Commands

### The five checks

```bash
awk -F: '$3 == 0 {print $1}' /etc/passwd
awk -F: '$2 == "" {print $1}' /etc/shadow
awk -F: '$3 >= 1000 && $3 < 2000 {print $1, $3}' /etc/passwd
awk -F: '{print $3}' /etc/passwd | sort | uniq -d
awk -F: '$7 !~ /nologin|false/ {print $1, $7}' /etc/passwd
```

```text
root
(no output above means none)
ubuntu 1000
root /bin/bash
sync /bin/sync
ubuntu /bin/bash
```

Line by line: only root has UID 0. No account has an empty shadow field. One regular user exists. No duplicate UIDs, since the fourth command printed nothing. Two accounts have real shells: root, and `ubuntu`; `sync` has `/bin/sync`, a legacy account whose "shell" runs `sync` and exits, which is why reading the shell field alone can mislead.

### Password status

```bash
passwd -S root
```

```text
root L 2026-11-23 0 99999 7 -1
```

Line by line: name, status `L` (locked), last change date, minimum, maximum, warning, inactive. `L` on root is normal when root login is disabled and sudo is used instead.

### Sessions

```bash
who
last -n 3
```

`who` was empty in the capture container, which is correct: no interactive session existed. `last` was not installed, so the honest result is "not available" rather than "nobody logged in"; on a server, install `util-linux` or read the journal.

## Files and configuration

| Path | Purpose |
|---|---|
| `/var/log/wtmp` | Successful logins, read by `last` |
| `/var/log/btmp` | Failed logins, read by `lastb` |
| `/var/log/lastlog` | Last login per UID |
| `/var/log/auth.log`, `/var/log/secure` | Authentication events |
| `journalctl _COMM=sshd` | SSH sessions from the journal |

## Guided walkthrough

1. Run the five checks and record the output.

   ```bash
   awk -F: '$3 == 0 {print $1}' /etc/passwd
   sudo awk -F: '$2 == "" {print $1}' /etc/shadow
   awk -F: '{print $3}' /etc/passwd | sort | uniq -d
   awk -F: '$7 !~ /nologin|false/ {print $1, $7}' /etc/passwd
   ```

2. Check status for each account with a shell.

   ```bash
   sudo passwd -S "$(id -un)"
   ```

3. Find accounts with expiry dates in the past.

   ```bash
   sudo awk -F: '$8 != "" {print $1, $8}' /etc/shadow
   ```

4. Look for recent logins, with a fallback.

   ```bash
   last -n 5 2>/dev/null || journalctl _COMM=sshd -n 5 --no-pager 2>/dev/null || echo "no session records available"
   ```

5. List privileged group members.

   ```bash
   getent group sudo 2>/dev/null || getent group wheel
   ```

## Common mistakes

### Concluding nobody logged in because `last` printed nothing

Cause: `wtmp` is missing or the package is not installed.

Fix: check `ls -l /var/log/wtmp` and `command -v last`; fall back to the journal.

### Missing an account with a real shell

Cause: grepping for `bash` only.

Fix: list every shell that is not `nologin` or `false`, and read `/etc/shells`.

### Trusting `passwd -S` alone

Cause: it reports password status, not account expiry or sudo rights.

Fix: combine it with `chage -l` and `sudo -l`.

### An audit that cannot be repeated

Cause: one-off commands typed into a terminal.

Fix: keep the commands in a script, print the date and hostname, and store the output.

## Security notes

- Accounts that can log in but never have are candidates for removal; so are accounts with expiry dates long past.
- `lastb` shows failed logins; a burst from one address is a brute-force attempt.
- Audit output contains account names and sometimes addresses; treat it as sensitive.
- Do not delete accounts during an audit; record, confirm with the owner, then remove.

## Who uses this

- System administrators: quarterly access reviews.
- DevOps engineers: image accounts and service identities drift.
- Network engineers: local accounts on appliances are excluded from central review.
- Security practitioners: this is the evidence for an access control audit.
- Support staff: a dormant account is usually someone who left.

## Debian and RHEL differences

| Item | Debian family | RHEL family |
|---|---|---|
| `last` package | `util-linux` or `wtmpdb` | `util-linux` |
| Failed logins | `lastb` | `lastb` |
| Auth log | `/var/log/auth.log` | `/var/log/secure` |
| Admin group | `sudo` | `wheel` |

## Exercises

**Beginner.** Run the five checks on your system and record the output with the date.

**Intermediate.** Identify every account with a login shell that is not a person, and explain what each is for.

**Challenge.** Write a one-page account review procedure: the commands, the findings to look for, who confirms each finding, and how removal is recorded.

## Knowledge check

1. Which file records successful logins?
2. Why can `last` print nothing on a working system?
3. What does `L` in `passwd -S` mean?
4. Why combine the shell field with account expiry?
5. Why should an audit be scripted?

## Summary and further reading

Account review is five checks plus session records: UID 0, empty passwords, duplicate UIDs, shelled service accounts, and dormant or expired accounts. Script it, date it, and keep the output.

- `man 1 last`, `man 8 lastlog`, `man 1 passwd`
- `man 5 wtmp` for the record format

## Navigation

Previous: [PAM](10-pam-architecture.md)
Next: [Module 05: Permissions](../05-permissions/README.md)
Module: [Module 04 overview](README.md)
