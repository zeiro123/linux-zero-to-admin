# Module 04: Users and groups

Identity on a Linux system: where accounts live, how passwords are stored, how privilege is delegated, and how to audit who can do what.

## Objectives

By the end of this module you can:

- Explain the identity model: UIDs, GIDs, accounts and groups.
- Read and edit the account databases field by field, safely.
- Delegate privilege precisely with sudo and a correct sudoers rule.
- Audit accounts and spot stale, shared or over-privileged ones.

## Prerequisites

- Module 03

## Time

About 13 hours for lessons and labs at an average pace.

## Lessons

| # | Lesson | Topics |
|---|---|---|
| 01 | [UID, GID and the identity model](01-uid-gid-and-the-identity-model.md) | numbers versus names; system accounts; `getent` |
| 02 | [/etc/passwd field by field](02-etc-passwd-field-by-field.md) | seven fields; why it is readable; `vipw` |
| 03 | [/etc/shadow and password hashing](03-etc-shadow-and-password-hashing.md) | nine fields; yescrypt; locked versus empty |
| 04 | [/etc/group and /etc/gshadow](04-etc-group-and-etc-gshadow.md) | primary and supplementary groups; `gpasswd` |
| 05 | [/etc/skel, login.defs and defaults](05-etc-skel-login-defs-and-defaults.md) | what a new account inherits |
| 06 | [useradd, usermod, userdel and adduser](06-useradd-usermod-userdel-versus-adduser.md) | create, modify, delete; `-aG` |
| 07 | [passwd, chage and password ageing](07-passwd-chage-and-password-ageing.md) | lock, expire, force a change |
| 08 | [sudo and sudoers](08-sudo-and-sudoers.md) | narrow rules; `visudo -c`; `sudo -l` |
| 09 | [su and switching identities](09-su-and-switching-identities.md) | the dash; `su -c`; `sudo -u` |
| 10 | [PAM](10-pam-architecture.md) | four stacks; control flags; lockout |
| 11 | [Account auditing and last logon](11-account-auditing-and-last-logon.md) | the five checks; session records |

## Labs

| Lab | What it builds |
|---|---|
| [Lab 01: Onboard a user](labs/lab-01-onboard-a-user.md) | an account built to a written request, with evidence |
| [Lab 02: Delegate with sudo](labs/lab-02-delegate-with-sudo.md) | one permitted command and a proven boundary |
| [Lab 03: Audit the accounts](labs/lab-03-audit-the-accounts.md) | a dated review an auditor would accept |

## Assessment

- [Exercises](exercises.md): fifteen tasks, three tiers
- [Solutions](solutions.md): worked answers, including the quiz
- [Quiz](quiz.md): twenty questions
- [Cheat sheet](cheatsheet.md): one page of commands

## What comes next

[Module 05: Permissions](../05-permissions/README.md). Feeds projects 02 and 05.

Back to the [repository overview](../README.md) or the [curriculum](../CURRICULUM.md).
