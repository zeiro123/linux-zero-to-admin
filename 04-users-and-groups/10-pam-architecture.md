---
title: PAM
module: 04
lesson: 10
difficulty: intermediate
time: 30 minutes
prerequisites: [04-09]
---

# PAM

| | |
|---|---|
| Difficulty | Intermediate |
| Estimated time | 30 minutes |
| Prerequisites | Lesson 04.09 |

## What you will be able to do

- Name the four PAM management groups and what each controls.
- Read a stack and explain what `required`, `requisite`, `sufficient` and `optional` mean.
- Find which service uses which stack.
- Debug a login failure that PAM is silently rejecting.

## Why it matters

Every authentication path on the system goes through PAM: `su`, `sudo`, SSH, `login`, `passwd`. A one-line change in a stack can lock every administrator out, and a misordered stack can let a password check pass while a lockout check is skipped.

When a login fails with no useful message, the answer is almost always a PAM module returning a decision that nothing reported.

## In plain language

PAM is a set of checkpoints that every login passes through. Each checkpoint is a list of small modules: check the password, check the account is not expired, check this is not a brute-force attempt, set up the session.

The service chooses which lists to use; PAM runs them in order.

## Technically

PAM has four **management groups**:

| Group | Question |
|---|---|
| `auth` | Are you who you say you are? |
| `account` | Is this account allowed right now? |
| `password` | May this password be changed, and is it acceptable? |
| `session` | What must happen for this session? |

Each module returns success or failure, and a **control flag** decides how that result affects the stack:

| Flag | Effect |
|---|---|
| `required` | Must succeed; failure is remembered and reported at the end |
| `requisite` | Must succeed immediately; failure stops the stack |
| `sufficient` | Success satisfies the stack if nothing earlier failed |
| `optional` | Result matters only if nothing else decides |
| `[success=N ...]` | Jump N modules on success |

Stacks live in `/etc/pam.d/<service>`; Debian systems share `common-*` files, RHEL systems use `system-auth` and `password-auth`.

## Diagram

```mermaid
flowchart LR
    S[Service: sshd, su, sudo] --> A[auth stack]
    A --> AC[account stack]
    AC --> P[password stack if changing]
    AC --> SE[session stack]
    SE --> OK[Session allowed]
    A -->|requisite failure| NO[Denied immediately]
```

Four stacks, evaluated in that order for a normal login.

## Commands

### Reading a stack

```bash
grep -v '^#' /etc/pam.d/common-auth | grep .
```

```text
auth	[success=1 default=ignore]	pam_unix.so nullok
auth	requisite			pam_deny.so
auth	required			pam_permit.so
```

Line by line: `pam_unix` checks the password; on success it jumps one module (`success=1`), skipping `pam_deny`. If it fails, `pam_deny` runs and stops the stack with a denial. `pam_permit` is reached only when the jump happened, and it always succeeds. `nullok` permits an empty password field, which is why removing it matters on hardened systems.

### The account stack

```bash
grep -v '^#' /etc/pam.d/common-account | grep .
```

```text
account	[success=1 new_authtok_reqd=done default=ignore]	pam_unix.so
account	requisite			pam_deny.so
account	required			pam_permit.so
```

Line by line: same shape, different question. `pam_unix` applies account ageing and lockout rules; `new_authtok_reqd=done` means "if the password must be changed, treat this check as complete" so the change prompt can run.

### Which stack a service uses

```bash
ls /etc/pam.d | head -8
grep -l common-auth /etc/pam.d/* 2>/dev/null | head -5
```

The first lists services with their own files; the second shows which include the shared stack. `sshd` and `su` are the two to check first when login behaves oddly.

## Files and configuration

| Path | Purpose |
|---|---|
| `/etc/pam.d/` | Per-service stacks |
| `/etc/pam.d/common-*` | Shared stacks on Debian family |
| `/etc/pam.d/system-auth`, `password-auth` | Shared stacks on RHEL family |
| `/etc/security/` | Module configuration: limits, pwquality, faillock |
| `/etc/pam.d/su` | Often restricts `su` to the wheel group |

## Guided walkthrough

1. Read all four stacks for `su`.

   ```bash
   grep -v '^#' /etc/pam.d/su | grep .
   ```

2. Find the shared auth stack and its jump logic.

   ```bash
   grep -v '^#' /etc/pam.d/common-auth | grep .
   ```

3. Check the password quality module configuration.

   ```bash
   grep -v '^#' /etc/security/pwquality.conf 2>/dev/null | grep . | head -4
   ```

4. Look at the session limits.

   ```bash
   grep -v '^#' /etc/security/limits.conf 2>/dev/null | grep . | head -4
   ```

5. Prove a failure is logged, by failing a `su` as a normal user.

   ```bash
   su - root -c id; sudo journalctl -t su -n 3 2>/dev/null | tail -3
   ```

## Common mistakes

### Everyone is locked out after a PAM edit

Cause: a `requisite` module placed before the password check, or a typo in a module path.

Fix: keep a root console open, edit with a backup, and test in a second session before closing the first.

### A password policy does not apply to SSH

Cause: `sshd` uses `password-auth` or `common-auth`; the change was made in the wrong file, or `UsePAM no`.

Fix: set `UsePAM yes` and edit the stack `sshd` actually includes.

### `pam_unix` succeeds but login still fails

Cause: the `account` stack rejected: expired account, lockout, time restriction.

Fix: read the account stack and the module logs; `faillock --user` shows lockout state.

### `nullok` allows empty passwords

Cause: the module option is present.

Fix: remove `nullok` from `common-auth` and `password-auth` on systems that must not accept empty passwords.

## Security notes

- PAM is the enforcement point for ageing, lockout and password quality; disabling a module disables the policy.
- `pam_faillock` is the modern lockout module; the older `pam_tally2` is deprecated.
- Editing PAM without a second session is how administrators lock themselves out of their own servers.
- PAM configuration is a common persistence target: a rogue module can accept any password. Integrity monitoring should cover `/etc/pam.d/`.

## Who uses this

- System administrators: password policy, lockout, session limits.
- DevOps engineers: containers often lack PAM stacks entirely, which changes behaviour.
- Network engineers: appliances use their own authentication stacks, not PAM.
- Security practitioners: PAM is the control point for authentication policy and a target.
- Support staff: "login fails with no error" is a PAM investigation.

## Debian and RHEL differences

| Item | Debian family | RHEL family |
|---|---|---|
| Shared stacks | `common-auth`, `common-account`, `common-password`, `common-session` | `system-auth`, `password-auth` |
| Management tool | `pam-auth-update` | `authselect` |
| Lockout module | `pam_faillock` | `pam_faillock` |

## Exercises

**Beginner.** List the modules in the `auth` stack for `su` and explain the first one.

**Intermediate.** Explain the jump logic in `[success=1 default=ignore]` and what happens when `pam_unix` fails.

**Challenge.** Write the change that would require a minimum password length on your distribution, name the file you edited, and describe how you would test it without locking yourself out.

## Knowledge check

1. What are the four PAM management groups?
2. What is the difference between `required` and `requisite`?
3. What does `success=1` do?
4. Where do Debian systems keep the shared stacks?
5. Why is editing PAM while logged in only once dangerous?

## Summary and further reading

PAM runs four stacks of modules for every authentication path, and the control flags decide how failures combine. Read the stack a service actually includes, keep a second session open, and treat `/etc/pam.d/` as privileged configuration.

- `man 5 pam.d`, `man 8 pam`, `man 8 pam_unix`, `man 8 pam_faillock`
- `pam(8)` and `pam_unix(8)` man pages: <https://man7.org/linux/man-pages/man8/pam.8.html>

## Navigation

Previous: [su and switching identities](09-su-and-switching-identities.md)
Next: [Account auditing and last logon](11-account-auditing-and-last-logon.md)
Module: [Module 04 overview](README.md)
