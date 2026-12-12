# Module 02: Filesystem and files

Navigate and manipulate the filesystem with confidence, and understand how files are stored on disk. After this module, "where is it" and "why is the disk full" have answers you can prove.

## Objectives

By the end of this module you can:

- Navigate the filesystem and explain what every top-level directory is for.
- Create, copy, move, rename and delete files safely.
- Explain hard links, symbolic links and inodes, and prove the difference in a lab.
- Find files by name, size, time, owner and permission with find.

## Prerequisites

- Module 01

## Time

About 15 hours for lessons and labs at an average pace.

## Lessons

| # | Lesson | Topics |
|---|---|---|
| 01 | [The Filesystem Hierarchy Standard](01-the-filesystem-hierarchy-standard.md) | why a standard exists; every top-level directory; the `/usr` merge |
| 02 | [A tour of every top-level directory](02-top-level-directories-tour.md) | what belongs where; pseudo-filesystems; what to back up |
| 03 | [Absolute and relative paths](03-absolute-and-relative-paths.md) | `.` and `..`; `pwd -P`; why scripts use absolute paths |
| 04 | [ls, cd and pwd](04-ls-cd-pwd.md) | reading a long listing; sorting; `-d`, `-i`, `-h` |
| 05 | [mkdir, touch, cp, mv and rm](05-mkdir-touch-cp-mv-rm.md) | `-p`; preserving attributes; rename versus copy; safe deletion |
| 06 | [file, stat and tree](06-file-stat-and-tree.md) | content type; four timestamps; script-friendly output |
| 07 | [Wildcards and brace expansion](07-wildcards-and-brace-expansion.md) | globbing; classes; ranges; counting matches first |
| 08 | [Hard links](08-hard-links.md) | one inode, several names; link counts; the two limits |
| 09 | [Symbolic links](09-symbolic-links.md) | stored paths; dangling links; loops; `readlink -f` |
| 10 | [Inodes and how files are stored](10-inodes-and-how-files-are-stored.md) | inode tables; `df -i`; `du` versus `df` |
| 11 | [find and locate](11-find-and-locate.md) | predicates; actions; safety; index staleness |
| 12 | [which, whereis and type](12-which-whereis-and-type.md) | lookup order; builtins versus binaries; `PATH` |

## Labs

| Lab | What it builds |
|---|---|
| [Lab 01: Build a directory tree](labs/lab-01-build-a-directory-tree.md) | a documented layout with a backup boundary |
| [Lab 02: Globbing drill](labs/lab-02-globbing-drill.md) | accurate predictions about what a pattern matches |
| [Lab 03: Links and inodes](labs/lab-03-links-and-inodes.md) | proof of the difference between hard and symbolic links |
| [Lab 04: Find hunt](labs/lab-04-find-hunt.md) | five audit answers as reproducible commands |

## Assessment

- [Exercises](exercises.md): eighteen tasks, three tiers
- [Solutions](solutions.md): worked answers, including the quiz
- [Quiz](quiz.md): twenty questions
- [Cheat sheet](cheatsheet.md): one page of commands

## What comes next

[Module 03: Text and streams](../03-text-and-streams/README.md). Feeds project 01.

Back to the [repository overview](../README.md) or the [curriculum](../CURRICULUM.md).
