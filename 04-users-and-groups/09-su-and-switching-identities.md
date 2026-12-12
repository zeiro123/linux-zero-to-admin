---
title: su and switching identities
module: 04
lesson: 09
difficulty: beginner
time: 20 minutes
prerequisites: [04-08]
---

# su and switching identities

| | |
|---|---|
| Difficulty | Beginner |
| Estimated time | 20 minutes |
| Prerequisites | Lesson 04.08 |

## What you will be able to do

- Switch to another account with and without a login shell, and explain the difference.
- Run a single command as another user without a full session.
- Choose between `su` and `sudo` for a given task.
- Explain why the dash matters for environment and working directory.

## Why it matters

`su alice` and `su - alice` produce different environments, and the difference explains a class of "it works in my shell but not theirs" problems: `PATH`, `HOME`, and the working directory.

Choosing `su` where `sudo` belongs also means sharing a root password across a team, which removes accountability.

## In plain language

`su` means "switch user". With a dash, it starts a full login session as that user, as if they had logged in. Without a dash, it borrows their identity but keeps your environment.

`sudo` runs one command as another user, usually root, without switching.

## Technically

`su - user` starts a login shell: it sets `HOME`, `SHELL`, `PATH` and the working directory from the target account, and reads the login files.

`su user` keeps the current environment except for a few variables, and stays in the current directory.

`su -c 'command'` runs one command and exits. Authentication is against the target account's password unless you are root, in which case no password is asked.

`sudo -i` starts a root login shell; `sudo -u user command` runs one command as that user.

## Diagram

```mermaid
flowchart LR
    S1["su - alice"] --> L[Login shell: HOME, PATH, cwd set]
    S2["su alice"] --> E[Current environment kept, cwd unchanged]
    S3["su - alice -c id"] --> O[One command, then exit]
    S4["sudo -u alice id"] --> O
```

The dash is the whole difference between the first two.

## Commands

### The dash

```bash
su - alice -c 'id; pwd'
su alice -c 'id; pwd'
```

```text
uid=2001(alice) gid=2000(devs) groups=2000(devs),27(sudo)
/home/alice
uid=2001(alice) gid=2000(devs) groups=2000(devs),27(sudo)
/
```

Line by line: both changed the identity. The first changed the working directory to alice's home and would have loaded her login files; the second stayed in `/` and kept the caller's environment, which is why `PATH` and `HOME` can still point at the original user's settings.

### One command

```bash
su - alice -c 'command -v python3 || echo "not on PATH"'
```

Line by line: `-c` runs a single command through the target's shell. Without `-`, the command would inherit the caller's `PATH`, which can make a command appear missing or, worse, resolve to a different binary.

### Sudo equivalents

```bash
sudo -i
sudo -u alice id
sudo -u alice -H bash -lc 'echo "$HOME"'
```

`-i` is a root login shell. `-u` sets the target user. `-H` sets `HOME` to the target's, which is otherwise inherited.

## Files and configuration

| Path | Purpose |
|---|---|
| `/etc/pam.d/su` | PAM policy for `su`, including whether wheel may use it |
| `/etc/login.defs` | `SU_WHEEL_ONLY` on some systems |
| `/etc/shells` | Valid shells for login |

## Guided walkthrough

1. Compare identity and working directory with and without the dash.

   ```bash
   su - alice -c 'id -un; pwd'; su alice -c 'id -un; pwd'
   ```

2. Compare an environment variable.

   ```bash
   su - alice -c 'echo "$HOME"'; su alice -c 'echo "$HOME"'
   ```

3. Run one command as another user with sudo, without switching.

   ```bash
   sudo -u alice id
   ```

4. Open a root login shell and leave it.

   ```bash
   sudo -i; id; exit
   ```

## Common mistakes

### `su: Authentication failure` as a normal user

Cause: `su` asks for the target's password, not yours.

Fix: use `sudo -u`, which authenticates you. For root, use `sudo -i`.

### Commands not found after `su -`

Cause: the target's `PATH` is minimal, or their login files are broken.

Fix: check with `su - alice -c 'echo $PATH'`, and test their actual login.

### `su` keeps the wrong `HOME`

Cause: the dash was omitted.

Fix: use `su -`.

### `su` allowed but should not be

Cause: `/etc/pam.d/su` does not restrict it to the admin group.

Fix: enable `pam_wheel.so` in the `su` stack where policy requires it.

## Security notes

- Sharing the root password to use `su` destroys individual accountability; `sudo` logs who ran what.
- `sudo -i` gives a root shell and must be constrained like any root access.
- `su` does not log the command the way `sudo` does; audit both paths.
- Restricting `su` to the `wheel` group reduces the paths to root.

## Who uses this

- System administrators: switching to service accounts to test behaviour.
- DevOps engineers: running one command as an application user without a session.
- Network engineers: vendor shells often provide a similar `enable` step.
- Security practitioners: `su` usage and root shell access are audit points.
- Support staff: `sudo -u` is the safe way to test as another user.

## Debian and RHEL differences

| Item | Debian family | RHEL family |
|---|---|---|
| `su` wheel restriction | optional, commented in `/etc/pam.d/su` | commonly enabled |
| Root password use | discouraged | discouraged |
| Default shell for root | bash | bash |

## Exercises

**Beginner.** Show the difference in working directory between `su -` and `su` for a throwaway account.

**Intermediate.** Compare `HOME` and `PATH` in both forms, and explain which one a service should use.

**Challenge.** A script must run one command as a web application user with that user's environment. Write the correct invocation and explain why `su user -c` would be wrong.

## Knowledge check

1. What does the dash change in `su`?
2. Whose password does `su` request?
3. What does `sudo -i` do?
4. Why is `su` worse for accountability than `sudo`?
5. What does `-H` do with `sudo -u`?

## Summary and further reading

`su -` starts a full session; `su` borrows identity and keeps your environment. `sudo -u` runs one command with your own authentication and better logging, which is why it is preferred.

- `man 1 su`, `man 8 sudo`, `man 5 pam.d`
- `man 8 pam_wheel`

## Navigation

Previous: [sudo and sudoers](08-sudo-and-sudoers.md)
Next: [PAM](10-pam-architecture.md)
Module: [Module 04 overview](README.md)
