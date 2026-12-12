---
title: passwd, chage and password ageing
module: 04
lesson: 07
difficulty: beginner
time: 20 minutes
prerequisites: [04-06]
---

# passwd, chage and password ageing

| | |
|---|---|
| Difficulty | Beginner |
| Estimated time | 20 minutes |
| Prerequisites | Lesson 04.06 |

## What you will be able to do

- Change a password as a user and as root, and force a change at next login.
- Set the ageing policy for one account and read the result in dates.
- Expire and reinstate an account without deleting it.
- Explain what each ageing field actually prevents.

## Why it matters

A contractor leaves and the account stays active for nine months; an auditor asks why. A shared service account has the same password as when it was created; nobody knows when that was. Ageing fields are how those questions get answered.

Forcing a change at next login is also the correct way to hand over a temporary password without it becoming permanent.

## In plain language

`passwd` changes the password. `chage` changes the rules around it: how long it lasts, when to warn, when to disable.

Think of `chage` as the calendar attached to the password.

## Technically

`chage -l user` prints the policy in dates and day counts. `-M` sets the maximum age, `-m` the minimum, `-W` the warning period, `-I` the inactive period, `-E` the account expiry date, and `-d 0` forces a change at next login.

`passwd` sets a password interactively; `-l` locks by prefixing the hash with `!`; `-u` unlocks; `-d` deletes the password (dangerous); `-S` shows status in one line.

Ageing is enforced by PAM at authentication, not by the shell, so an expired password blocks login regardless of method.

## Diagram

```mermaid
flowchart LR
    C[Password changed] --> M{max days reached?}
    M -->|no| OK[Login allowed]
    M -->|yes| W[Warning period]
    W --> E{Expired?}
    E -->|yes| F[Force change at login]
    F --> I{inactive period passed?}
    I -->|yes| L[Account disabled]
```

Three clocks: warning, expiry, inactivity.

## Commands

### Reading and setting policy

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

Line by line: `99999` is the default maximum, which means never. After `chage -M 90 -W 7`, `Password expires` reads `Mar 12, 2027`, three months after the last change, with a week of warnings.

### Forcing a change

```bash
chage -d 0 alice
```

Line by line: sets the last-change day to zero, which makes the password expired immediately; the next login must change it. This is how a temporary password is issued.

### Locking and status

```bash
passwd -l alice
passwd -S alice
passwd -u alice
```

`-S` prints one line: name, status (`L` locked, `P` usable, `NP` no password), date of last change, and the ageing fields. It is the fastest audit for a single account.

## Files and configuration

| Path | Purpose |
|---|---|
| `/etc/shadow` | Fields 3 to 8 hold the ageing |
| `/etc/login.defs` | Defaults for new accounts |
| `/etc/pam.d/common-password` | Enforces quality rules, not ageing |

## Guided walkthrough

1. Read the current policy.

   ```bash
   sudo chage -l alice | head -3
   ```

2. Set a 90-day maximum with a week of warning, then read it again.

   ```bash
   sudo chage -M 90 -W 7 alice; sudo chage -l alice | head -2
   ```

3. Force a change at next login.

   ```bash
   sudo chage -d 0 alice; sudo chage -l alice | head -1
   ```

4. Expire the account with a date, then remove the expiry.

   ```bash
   sudo chage -E 2026-12-31 alice; sudo chage -l alice | grep 'Account expires'
   sudo chage -E -1 alice
   ```

5. Check status in one line.

   ```bash
   sudo passwd -S alice
   ```

## Common mistakes

### `chage: Permission denied`

Cause: only root can change another account's ageing.

Fix: `sudo`, or let users change their own password (PAM handles the rest).

### An expired password still allows SSH key login

Cause: key authentication does not always trigger the password change prompt, depending on PAM configuration.

Fix: check `UsePAM yes` in sshd and the `account` stack; test the actual authentication method.

### Setting `-m` above `-M`

Cause: the minimum cannot exceed the maximum.

Fix: set the maximum first, then the minimum.

### Account expiry and password expiry confused

Cause: two different clocks.

Fix: password expiry forces a change; account expiry disables login entirely. Use both for offboarding.

## Security notes

- Ageing reduces the window for a stolen password, but does not stop reuse; PAM's password history is separate.
- `passwd -d` removes the password entirely, which on a password-authenticated service means no authentication.
- Temporary passwords must be forced to change (`chage -d 0`) and delivered out of band.
- Account expiry (`chage -E`) is a real lock; `passwd -l` alone does not stop SSH keys.

## Who uses this

- System administrators: contractor offboarding and policy compliance.
- DevOps engineers: service accounts need deliberate ageing, often "never" with compensating controls.
- Network engineers: appliance accounts follow the same model.
- Security practitioners: dormant accounts with no expiry are standard findings.
- Support staff: "my password expired" is a PAM prompt, not a fault.

## Debian and RHEL differences

| Item | Debian family | RHEL family |
|---|---|---|
| Tool | `chage` | `chage` |
| Status line | `passwd -S` | `passwd -S` |
| Policy source | `/etc/login.defs` | `/etc/login.defs` |

## Exercises

**Beginner.** Read your account's ageing and state when the password expires.

**Intermediate.** Set a 60-day maximum on a throwaway account, force a change, and show both results in `chage -l`.

**Challenge.** Design a policy for three account types: interactive staff, contractors, and service accounts. Give the ageing values and one compensating control for any "never".

## Knowledge check

1. What does `-M` control?
2. What does `chage -d 0` do?
3. What is the difference between password expiry and account expiry?
4. What does `passwd -S` report?
5. Why might an expired password still allow key-based SSH?

## Summary and further reading

`passwd` changes the secret; `chage` changes the clocks around it. Force a change with `-d 0`, disable with `-E`, and remember that account expiry is the real lock.

- `man 1 chage`, `man 1 passwd`, `man 5 shadow`
- `man 8 pam_unix` for how ageing is enforced

## Navigation

Previous: [useradd, usermod, userdel and adduser](06-useradd-usermod-userdel-versus-adduser.md)
Next: [sudo and sudoers](08-sudo-and-sudoers.md)
Module: [Module 04 overview](README.md)
