---
title: Unix, GNU and Linux history
module: 01
lesson: 02
difficulty: beginner
time: 30 minutes
prerequisites: [01-01]
---

# Unix, GNU and Linux history

| | |
|---|---|
| Difficulty | Beginner |
| Estimated time | 30 minutes |
| Prerequisites | Lesson 01.01 |

## What you will be able to do

- Put Unix, GNU and Linux in the right order and explain what each contributed.
- Explain why the same command can come from different projects on two systems.
- Describe what the GPL requires, in one sentence, without looking it up.
- Recognise which parts of your system are kernel, which are GNU tools and which are distribution choices.

## Why it matters

An error message says `ls: unrecognised option`. A colleague says "it works on my machine". The difference is not the kernel: it is which implementation of `ls` the distribution shipped. On Ubuntu 26.04 that can be a Rust rewrite of the GNU tool, not GNU's own. Someone who knows the history knows where to look; someone who does not spends an afternoon reinstalling packages.

History also explains why documentation refers to "GNU coreutils" and "POSIX" when you are on a Linux system, and why the same flag can mean different things on a server and a Mac.

## In plain language

Unix was the original workshop, built in a research lab in the late 1960s. Its ideas were good, so people copied the design, legally or otherwise.

GNU was a project to rebuild every tool in that workshop as free software, because the original was proprietary. It built almost everything except the core: the manager of the building.

Linux was that missing core, written from scratch by a student in Finland in 1991. Put GNU's tools on Linux's core and you have a complete system.

## Technically

**Unix** began at Bell Labs in 1969, written by Ken Thompson and Dennis Ritchie, and rewritten in C by 1973. Because it was written in a portable language and distributed to universities, it spread widely, and its design choices still shape Linux: everything is a file, small tools that do one thing, pipes, a hierarchical filesystem, a single root.

**BSD** grew from Berkeley's version of Unix, and added the TCP/IP stack that much of the internet still descends from.

**GNU** was announced by Richard Stallman in 1983: a complete, free, Unix-compatible operating system. The project produced the compiler (gcc), the shell (bash), the editor (Emacs), the C library (glibc) and the core utilities: `ls`, `cp`, `rm`, `cat`. Its licence, the GNU General Public License, requires that derived work be distributed under the same terms.

**Linux** is the kernel. Linus Torvalds released version 0.01 in 1991 and licensed it under the GPL in 1992. Combined with GNU userspace, the result is a complete system, which is why "GNU/Linux" is the pedantically correct name and "Linux" is what everyone says.

**Distributions** assembled the pieces into installable systems from 1993 onwards: Slackware and Debian first, then Red Hat and others. A distribution chooses the kernel version, the userspace tools, the package manager, the init system and the defaults.

Even the core utilities can differ. On the system used to write this lesson:

```text
lrwxrwxrwx 1 root root 29 Mar 30  2026 /usr/bin/ls -> ../lib/cargo/bin/coreutils/ls
```

and the package that owns it:

```text
coreutils-from-uutils: /usr/bin/ls
```

Line by line: `ls` is a symbolic link into a Cargo directory, which means a Rust build, and the owning package is called `coreutils-from-uutils`. Ubuntu 26.04 ships the uutils rewrite of coreutils by default on this image. That is a distribution decision, made 30 years after the tools were written, and it is why lesson 00.04 found a different exit status for `sha256sum -c` than GNU's version.

## Diagram

```mermaid
flowchart LR
    A[Unix 1969] --> B[BSD 1977]
    A --> C[System V]
    A --> D[GNU project 1983]
    D --> E[bash, gcc, glibc, coreutils]
    F[Linux kernel 1991] --> G[GPL 1992]
    E --> H[GNU/Linux system]
    G --> H
    H --> I[Distributions 1993 onwards]
    I --> J[Debian, Ubuntu]
    I --> K[Red Hat, Fedora, Rocky, Alma]
```

Unix supplied the design, GNU supplied the tools, Linux supplied the kernel, and distributions assembled and maintain the result.

## Commands

### bash --version

Purpose: show which shell implementation and version you have.

```bash
bash --version | head -1
```

```text
GNU bash, version 5.3.9(1)-release (x86_64-pc-linux-gnu)
```

Line by line: the project (`GNU bash`), the version, the release number in brackets, and the target architecture. On macOS the same command shows an older bash, because Apple ships bash 3.2 for licensing reasons; that is a distribution decision too, and a common source of "works on Linux, fails on my laptop".

### dpkg -S and rpm -qf

Purpose: ask the package manager which package owns a file. This is how you find out where a tool actually came from.

```bash
dpkg -S /usr/bin/ls
```

```text
coreutils-from-uutils: /usr/bin/ls
```

On the RHEL family the equivalent is `rpm -qf /usr/bin/ls`, which prints the package name, version and release. Module 07 covers both properly; here the point is that the answer is a package name, and the package name is a distribution's choice.

## Files and configuration

| Path | What it holds |
|---|---|
| `/usr/bin/` | Most user commands; often symlinks to the implementation |
| `/lib/cargo/bin/coreutils/` | Rust implementations on this system |
| `/usr/share/doc/<package>/` | Copyright, changelog and licence for each package |
| `/usr/share/common-licenses/` | Full licence texts on Debian-family systems |
| `/usr/share/licenses/<package>/` | Licence texts on RHEL-family systems |

Reading `/usr/share/doc/coreutils-from-uutils/copyright` tells you exactly which project, version and licence produced the `ls` you just ran. That is the practical use of knowing the history.

## Guided walkthrough

1. Confirm the kernel and its version.

   ```bash
   uname -r
   ```

2. Confirm the shell and its project.

   ```bash
   bash --version | head -1
   ```

3. Find out which package owns two tools you use constantly.

   ```bash
   dpkg -S /usr/bin/ls
   dpkg -S /usr/bin/awk
   ```

4. Read the copyright file for one of them.

   ```bash
   head -30 /usr/share/doc/coreutils-from-uutils/copyright
   ```

5. Identify the C library, the other half of the GNU userspace.

   ```bash
   ldd --version | head -1
   ```

6. Notice that `sh` is not bash on this system.

   ```bash
   ls -l /bin/sh
   ```

## Common mistakes

### Assuming `sh` is bash

Cause: scripts written with bash features (`[[ ]]`, arrays) and run with `sh`.

Fix: `sh` is a POSIX shell, and on Ubuntu it is `dash`. Write portable scripts for `sh`, or declare `#!/bin/bash` explicitly. Lesson 01.07 covers the difference.

### Assuming flags behave the same everywhere

Cause: `ls --color=auto` or `grep -P` on systems where the implementation differs.

Fix: check `--version` and the manual page of the tool on that machine. Portable scripts stick to POSIX options.

### Believing the licence is decoration

Cause: copying GPL code into a product and treating the licence as a formality.

Fix: the GPL's obligations are conditions of the permission to copy. Lesson 01.05 covers what each common licence requires.

## Security notes

- Free software means you can read the code; it does not mean the code is audited. Trust comes from provenance, signatures and review, not from the licence.
- Check where a binary came from before you trust it: `dpkg -S` or `rpm -qf`, and the package's signature.
- A rewritten core utility can behave differently in edge cases; the checksum exit status in lesson 00.04 is a concrete example with security consequences.
- Historical compatibility means very old protocols and defaults still exist in the stack. Module 09 covers TLS versions and legacy protocols.

## Who uses this

- System administrators: know which implementation they are supporting, especially across mixed fleets.
- DevOps engineers: container base images bake in these choices, so two images can behave differently with identical scripts.
- Network engineers: GNU userland on routers and appliances explains many command differences from vendor documentation.
- Security practitioners: licence and provenance questions appear in supply-chain reviews.
- Support staff: "which version, on which system" is the first question that resolves most flag errors.

## Debian and RHEL differences

| Question | Debian family | RHEL family |
|---|---|---|
| Which package owns a file | `dpkg -S <file>` | `rpm -qf <file>` |
| Licence texts | `/usr/share/doc/<pkg>/copyright` | `/usr/share/licenses/<pkg>/` |
| Default `sh` | `dash` on Ubuntu and Debian | `bash` in POSIX mode |
| Default coreutils | GNU historically, uutils on Ubuntu 26.04 images | GNU coreutils |

## Exercises

**Beginner.** Find the package that owns `cp` and the package that owns `awk` on your system. Record both names.

**Intermediate.** Read the copyright file of one package and answer: which project, which licence, and which version.

**Challenge.** Write three sentences explaining to a non-technical manager why two "Linux servers" can behave differently, using the `ls` implementation as your example.

## Knowledge check

1. What did Unix contribute, and when did it begin?
2. What did the GNU project produce, and what was it missing?
3. What did the Linux kernel add, and under which licence?
4. Why can `ls` on two Linux systems be different programs?
5. What does the GPL require of derived work?

## Summary and further reading

Unix gave the design, GNU gave the tools, Linux gave the kernel, and distributions made the choices that fill in the rest. Those choices are visible in package names and copyright files, and they explain behaviour differences that look like bugs until you know where to look.

- The GNU Project: <https://www.gnu.org/gnu/thegnuproject.html>
- The Unix Heritage Society archive: <https://www.tuhs.org/>
- uutils coreutils: <https://github.com/uutils/coreutils>

## Navigation

Previous: [What an operating system does](01-what-an-operating-system-does.md)
Next: [Kernel versus distribution](03-kernel-versus-distribution.md)
Module: [Module 01 overview](README.md)
