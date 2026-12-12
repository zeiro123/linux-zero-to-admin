# Module 05: Permissions

Control who can read, write and execute what: on files, directories, shared areas and privileged programs.

## Objectives

By the end of this module you can:

- Reason about permissions on files and on directories separately.
- Set modes symbolically and numerically, and control defaults with umask.
- Explain SUID, SGID and the sticky bit, and find every such file.
- Use ACLs and capabilities where the traditional modes are the wrong tool.

## Prerequisites

- Module 04

## Time

About 12 hours for lessons and labs at an average pace.

## Lessons

| # | Lesson | Topics |
|---|---|---|
| 01 | [rwx on files](01-rwx-on-files.md) | read, write, execute; truncation; noexec |
| 02 | [rwx on directories](02-rwx-on-directories.md) | list, traverse, delete; why names and contents differ |
| 03 | [Symbolic and numeric modes](03-symbolic-and-numeric-modes.md) | octal; `u+x`; the fourth digit; `X` |
| 04 | [chmod, chown and chgrp](04-chmod-chown-chgrp.md) | ownership; symlinks; safe recursion |
| 05 | [umask and default permissions](05-umask-and-default-permissions.md) | 666/777 minus umask; per-service |
| 06 | [SUID](06-suid.md) | effective UID; why scripts are ignored; audits |
| 07 | [SGID](07-sgid-and-directory-inheritance.md) | group inheritance in shared directories |
| 08 | [The sticky bit](08-sticky-bit-and-shared-directories.md) | deletion protection in `/tmp` |
| 09 | [Access control lists](09-access-control-lists.md) | named entries; the mask; defaults |
| 10 | [File attributes and capabilities](10-file-attributes-and-capabilities.md) | `chattr`; capabilities instead of SUID |

## Labs

| Lab | What it builds |
|---|---|
| [Lab 01: Shared team directory](labs/lab-01-shared-team-directory.md) | SGID and sticky working together |
| [Lab 02: Break and repair permissions](labs/lab-02-break-and-fix-permissions.md) | diagnosis from symptoms |
| [Lab 03: Capabilities in practice](labs/lab-03-capabilities-in-practice.md) | one privilege instead of root |

## Assessment

- [Exercises](exercises.md): fourteen tasks, three tiers
- [Solutions](solutions.md): worked answers, including the quiz
- [Quiz](quiz.md): twenty questions
- [Cheat sheet](cheatsheet.md): one page of commands

## What comes next

[Module 06: Processes and boot](../06-processes-and-boot/README.md). Feeds projects 02 and 05.

Back to the [repository overview](../README.md) or the [curriculum](../CURRICULUM.md).
