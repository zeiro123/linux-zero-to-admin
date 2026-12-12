# Module 01: Linux foundations

What Linux is, where it came from, what a distribution contains, and how to talk to a shell. This is the vocabulary module: every later module assumes it.

## Objectives

By the end of this module you can:

- Explain what an operating system, a kernel and a distribution each are.
- Describe how Unix, GNU and Linux relate, and what a licence permits.
- Identify your shell, read a prompt and parse a command line.
- Find authoritative help with man, info, apropos and the shell's own completion.

## Prerequisites

- Module 00

## Time

About 13 hours for lessons and labs at an average pace.

## Lessons

| # | Lesson | Topics |
|---|---|---|
| 01 | [What an operating system does](01-what-an-operating-system-does.md) | five jobs; the kernel boundary; system calls; reading `uname` |
| 02 | [Unix, GNU and Linux history](02-unix-gnu-and-linux-history.md) | Unix, BSD, GNU, the kernel; why implementations differ |
| 03 | [Kernel versus distribution](03-kernel-versus-distribution.md) | upstream versus distribution kernels; modules; support |
| 04 | [Distribution families and release models](04-distribution-families-and-release-models.md) | fixed and rolling; backporting; choosing for a workload |
| 05 | [Open-source licences](05-open-source-licences.md) | copyleft and permissive; GPL, MIT, Apache, AGPL; compatibility |
| 06 | [Terminal, console, TTY and shell](06-terminal-console-tty-and-shell.md) | console, virtual terminals, pseudo-terminals; `tty`, `stty` |
| 07 | [bash, zsh and sh](07-bash-zsh-and-sh.md) | POSIX versus bash; shebangs; portability traps |
| 08 | [The prompt and command syntax](08-the-prompt-and-command-syntax.md) | `PS1`; options and arguments; quoting and expansion order |
| 09 | [Getting help with man, info and apropos](09-getting-help-man-info-apropos.md) | sections; `man -w`; `apropos`; `/usr/share/doc` |
| 10 | [Tab completion, history and shortcuts](10-tab-completion-history-shortcuts.md) | readline; completion; history configuration |
| 11 | [Text encoding, locale and time zone](11-text-encoding-and-locale.md) | UTF-8; locale categories; UTC on servers |

## Labs

| Lab | What it builds |
|---|---|
| [Lab 01: Identify your system](labs/lab-01-identify-your-system.md) | a one-page inventory with evidence for every claim |
| [Lab 02: Explore the shell](labs/lab-02-shell-exploration.md) | accurate predictions of expansion and quoting |
| [Lab 03: Man page workout](labs/lab-03-man-page-workout.md) | five answers from local documentation, offline |

## Assessment

- [Exercises](exercises.md): sixteen tasks, three tiers
- [Solutions](solutions.md): worked answers, including the quiz
- [Quiz](quiz.md): twenty questions
- [Cheat sheet](cheatsheet.md): one page of commands

## What comes next

[Module 02: Filesystem and files](../02-filesystem-and-files/README.md). Feeds project 01.

Back to the [repository overview](../README.md) or the [curriculum](../CURRICULUM.md).
