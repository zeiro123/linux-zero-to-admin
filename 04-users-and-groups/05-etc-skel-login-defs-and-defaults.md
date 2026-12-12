---
title: /etc/skel, login.defs and defaults
module: 04
lesson: 05
difficulty: beginner
time: 20 minutes
prerequisites: [04-04]
---

# /etc/skel, login.defs and defaults

| | |
|---|---|
| Difficulty | Beginner |
| Estimated time | 20 minutes |
| Prerequisites | Lesson 04.04 |

## What you will be able to do

- Explain what a new account receives and from where.
- Read the settings that decide UID ranges, home creation and password ageing.
- Change a default so that every future account inherits it.
- Predict what `useradd` will do with and without its defaults file.

## Why it matters

Every account created on a fleet inherits defaults. If the default shell is `/bin/sh`, or home directories are not created, or the password policy is "never expires", the mistake is repeated for every user until someone notices.

Baselines are built from these files, which is why an auditor asks about them before looking at individual accounts.

## In plain language

`/etc/skel` is the starter pack: the files copied into a new user's home.

`/etc/login.defs` is the house rules: which numbers to use, whether to make a home directory, when passwords expire.

## Technically

`useradd -m` copies `/etc/skel` into the new home, preserving permissions and ownership. Typical contents on Ubuntu are `.bashrc`, `.profile` and `.bash_logout`; on the RHEL family, `.bash_profile`, `.bashrc` and `.bash_logout`.

`/etc/login.defs` supplies defaults for the shadow tools:

| Key | Meaning |
|---|---|
| `UID_MIN`, `UID_MAX` | Range for regular users |
| `GID_MIN`, `GID_MAX` | Range for regular groups |
| `CREATE_HOME` | Whether `useradd` creates the home |
| `PASS_MAX_DAYS`, `PASS_MIN_DAYS`, `PASS_WARN_AGE` | Ageing defaults |
| `ENCRYPT_METHOD` | Hash algorithm for new passwords |
| `USERGROUPS_ENAB` | Create a personal group per user |
| `UMASK` | Default permissions for new homes |

`useradd -D` prints the defaults stored in `/etc/default/useradd` (`GROUP`, `HOME`, `INACTIVE`, `EXPIRE`, `SHELL`, `SKEL`), which are separate from `login.defs` and are what `useradd` actually applies.

## Diagram

```mermaid
flowchart LR
    C[useradd -m alice] --> D["/etc/default/useradd"]
    C --> L["/etc/login.defs"]
    C --> S["/etc/skel"]
    D --> P["/etc/passwd entry"]
    L --> P
    S --> H["/home/alice files"]
```

Three sources, two outputs: the account record and the home directory.

## Commands

### Inspecting the defaults

```bash
useradd -D
```

```text
GROUP=100
GROUPS=
HOME=/home
INACTIVE=-1
EXPIRE=
SHELL=/bin/sh
SKEL=/etc/skel
USRSKEL=/usr/etc/skel
CREATE_MAIL_SPOOL=no
LOG_INIT=yes
```

Line by line: `SHELL=/bin/sh` is the default for accounts created without `-s`, which is rarely what an interactive user wants. `INACTIVE=-1` means no automatic disabling after expiry. `SKEL` points at the directory copied into a new home.

### login.defs

```bash
grep -E '^(UID_MIN|UID_MAX|PASS_MAX_DAYS|CREATE_HOME|ENCRYPT_METHOD|UMASK)' /etc/login.defs
```

```text
PASS_MAX_DAYS	99999
UID_MIN			 1000
UID_MAX			60000
ENCRYPT_METHOD YESCRYPT
```

Line by line: regular users start at 1000 and stop at 60000; passwords never expire unless the policy sets a maximum; new hashes use yescrypt. `CREATE_HOME` and `UMASK` were not set in this file, so the compiled defaults apply: no home unless `-m` is given, and mode 022.

### skel

```bash
ls -A /etc/skel
```

```text
.bash_logout
.bashrc
.profile
```

Line by line: a logout hook, an interactive shell configuration, and a login profile. Adding a file here means every future account receives it, which is a convenient and quiet way to deploy a shell policy.

## Files and configuration

| Path | Purpose |
|---|---|
| `/etc/skel` | Files copied into a new home |
| `/etc/login.defs` | Ranges, ageing and hashing defaults |
| `/etc/default/useradd` | What `useradd` actually applies by default |
| `/usr/etc/skel` | Vendor skeleton, referenced but rarely used |

## Guided walkthrough

1. Read the actual defaults `useradd` will use.

   ```bash
   useradd -D
   ```

2. Read the policy defaults.

   ```bash
   grep -E 'PASS_|UID_|ENCRYPT' /etc/login.defs | head -8
   ```

3. List the skeleton contents.

   ```bash
   ls -A /etc/skel
   ```

4. Create a throwaway user with and without a home, and compare.

   ```bash
   sudo useradd -m skel-test; sudo ls -A /home/skel-test; sudo userdel -r skel-test
   ```

5. Prove the shell default matters by creating a user without `-s`.

   ```bash
   sudo useradd tmp-shell; getent passwd tmp-shell; sudo userdel tmp-shell
   ```

## Common mistakes

### A new user gets `sh` instead of `bash`

Cause: the default shell in `/etc/default/useradd` was not overridden with `-s`.

Fix: set `SHELL=/bin/bash` in `/etc/default/useradd` for future accounts, or use `-s` explicitly; `usermod -s` fixes existing ones.

### A new user has no home directory

Cause: `CREATE_HOME` is not enabled and `-m` was not given.

Fix: `useradd -m`, or set `CREATE_HOME yes` in `/etc/login.defs`. Existing accounts need `mkhomedir_helper` or a manual `mkdir` with correct ownership.

### The same file appears in every new home, unwanted

Cause: something was added to `/etc/skel` and is now inherited.

Fix: remove it from `/etc/skel`, and clean existing homes deliberately; the skeleton is not re-applied.

## Security notes

- `/etc/skel` is the right place for a restrictive `.bashrc`, but also a place to plant something unnoticed; review changes to it like any privileged configuration.
- A skeleton file with group or world write permission propagates that weakness to every account.
- Ageing defaults of 99999 mean passwords never expire, which fails most policy baselines; check the policy, not the file alone.

## Who uses this

- System administrators: standardise shells, umask and prompt for the fleet.
- DevOps engineers: image build steps often replace `/etc/skel`.
- Network engineers: appliance defaults follow the same pattern with different files.
- Security practitioners: skeleton tampering is a persistence technique.
- Support staff: "every new user has the wrong prompt" is a skeleton question.

## Debian and RHEL differences

| Item | Debian family | RHEL family |
|---|---|---|
| Skel files | `.bashrc`, `.profile`, `.bash_logout` | `.bash_profile`, `.bashrc`, `.bash_logout` |
| Default shell in `useradd -D` | `/bin/sh` | `/bin/bash` |
| `USERGROUPS_ENAB` | `yes` | `yes` |

## Exercises

**Beginner.** List the files in `/etc/skel` and explain what each does.

**Intermediate.** Create two throwaway users, one with `-m` and one without, and compare their homes. Delete both.

**Challenge.** A fleet policy requires Bash, a 0600 umask for new files and password ageing of 90 days. Write the changes, and explain which file governs which part.

## Knowledge check

1. Where do the files in a new home come from?
2. Which file holds the defaults `useradd -D` prints?
3. Which file holds UID ranges and ageing?
4. Why might a new user get `/bin/sh`?
5. Why does a password never expire by default?

## Summary and further reading

New accounts are assembled from three sources: `/etc/default/useradd` for the tool's defaults, `/etc/login.defs` for ranges and policy, and `/etc/skel` for home contents. Change them deliberately; they multiply.

- `man 5 login.defs`, `man 8 useradd`, `man 5 skel` where present
- `man 8 useradd` for `-D` and the defaults file

## Navigation

Previous: ["/etc/group and /etc/gshadow"](04-etc-group-and-etc-gshadow.md)
Next: [useradd, usermod, userdel and adduser](06-useradd-usermod-userdel-versus-adduser.md)
Module: [Module 04 overview](README.md)
