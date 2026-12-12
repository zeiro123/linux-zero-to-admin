---
title: Getting help with man, info and apropos
module: 01
lesson: 09
difficulty: beginner
time: 30 minutes
prerequisites: [01-08]
---

# Getting help with man, info and apropos

| | |
|---|---|
| Difficulty | Beginner |
| Estimated time | 30 minutes |
| Prerequisites | Lesson 01.08 |

## What you will be able to do

- Find the right manual page for a command, a file format, a system call or a configuration file.
- Navigate a manual page and read the sections that matter first.
- Search by description when you know the job but not the command name.
- Recognise when a page documents a different implementation of the tool you just ran.

## Why it matters

A command rejects an option that the internet says exists. The manual page on your machine, for your version, is the authoritative answer, and `man -w` shows which page you are actually reading. Administrators who check the page stop guessing; those who do not spend hours on advice written for another distribution or an older release.

The manual is also the only documentation guaranteed to be installed on a server with no internet access, which is exactly the situation during an incident.

## In plain language

The manual is the official instruction book that ships with the software. It is dense, organised by topic and section, and it is written for people who already know the vocabulary.

You do not read a manual cover to cover. You look up one thing: what an option does, which file it reads, or what a return value means.

## Technically

Manual pages are organised in numbered sections, and the number is part of the reference:

| Section | Contents |
|---|---|
| 1 | User commands |
| 2 | System calls |
| 3 | Library functions |
| 4 | Special files and devices |
| 5 | File formats and configuration |
| 6 | Games |
| 7 | Conventions, protocols, overviews |
| 8 | System administration commands |

A page named `passwd` exists in section 1 (the command) and section 5 (the file). `man passwd` shows the first match; `man 5 passwd` shows the file format. Learning to add the section number is the difference between a useful answer and a confusing one.

Manual pages are written in a macro language and installed compressed. `man -w` prints the file that would be read, which is how you find out which implementation you have. `apropos` searches the short descriptions; `man -k` is the same thing. `info` reads GNU's hypertext documentation, which is often more complete than the man page for GNU tools.

## Diagram

```mermaid
flowchart TD
    Q{You know...} -->|the command name| M[man command]
    Q -->|the job, not the name| A[apropos keyword]
    Q -->|a file format| S[man 5 filename]
    Q -->|a system call| C[man 2 call]
    M --> P{Which implementation?}
    P --> W[man -w shows the file]
    A --> M
```

Start from what you know: a name, a job, a file or a call. The section number resolves ambiguity.

## Commands

### man

Purpose: display a manual page.

```bash
man ls
```

Common navigation keys: `space` next page, `b` back, `/pattern` search, `n` next match, `g` top, `G` bottom, `q` quit. In `less`, which `man` uses, `h` shows help.

Useful options:

| Option | Effect |
|---|---|
| `-k <keyword>` | Same as `apropos` |
| `-w <page>` | Print the file that would be displayed |
| `-a <page>` | Show every matching page in order |
| `-f <page>` | Same as `whatis`: one-line description |

### man -w: which page are you reading?

Purpose: show the file behind the page, revealing the implementation.

```bash
man -w ls
man -w printf
```

```text
/usr/share/man/man1/rust-ls.1.gz
/usr/share/man/man1/rust-printf.1.gz
```

Line by line: `man1` is section 1, and the name `rust-ls` tells you the page documents the Rust implementation, which matches the `uutils` package found in lesson 01.02. On a system with GNU coreutils the same command prints `/usr/share/man/man1/ls.1.gz`. If the page describes options your command rejects, this is the first thing to check.

### apropos

Purpose: search the one-line descriptions of all manual pages.

```bash
apropos "copy files"
```

```text
cp (1)               - copy files and directories
git-checkout-index (1) - Copy files from the index to the working tree
gnucp (1)            - copy files and directories
gnuinstall (1)       - copy files and set attributes
```

Line by line: each result is `name (section) - description`. `cp` and `gnucp` both appear because this system ships both implementations and each has its own page. The section number tells you where to look next.

`apropos` uses a database built by `mandb`. If it returns `nothing appropriate`, the database is missing or stale: run `sudo mandb` (the package is `man-db`).

### info

Purpose: read GNU's own documentation format, which is hierarchical and sometimes more current.

```bash
info coreutils
```

Navigation: `space` scroll, `n` next node, `p` previous, `u` up, `l` last, `q` quit. `info` pages often contain worked examples the man page lacks, and the manual pages for GNU tools frequently say "the full documentation is maintained as a Texinfo manual".

## Files and configuration

| Path | Purpose |
|---|---|
| `/usr/share/man/man<N>/` | Manual pages by section |
| `/usr/share/info/` | Texinfo documents |
| `/usr/share/doc/<package>/` | READMEs, examples, changelogs |
| `/etc/manpath.config` | Search path on Debian-family systems |
| `/var/cache/man/` | The `apropos` database |

`/usr/share/doc/<package>/` is underrated: it often contains an `examples/` directory with working configuration files.

## Guided walkthrough

1. Read the first screen of a manual page and identify its sections.

   ```bash
   man ls
   ```

   Look at NAME, SYNOPSIS, DESCRIPTION, OPTIONS, FILES, SEE ALSO. Leave with `q`.

2. Find out which implementation you are reading.

   ```bash
   man -w ls
   ```

3. Find the page for the password file format, not the command.

   ```bash
   man 5 passwd
   ```

4. Search by description.

   ```bash
   apropos "disk usage"
   ```

5. Read a one-line summary.

   ```bash
   whatis cp
   ```

6. Open the GNU documentation for the same tool and compare depth.

   ```bash
   info coreutils
   ```

## Common mistakes

### `No manual entry for <name>`

Cause: the manual page package is not installed, or the name is a shell builtin.

Fix: builtins use `help`. For missing pages, install `man-db` and the relevant `man-pages` package; minimal container images often ship neither.

### `nothing appropriate`

Cause: no `apropos` database.

Fix: `sudo mandb`. On some systems the database is built by a timer; check `systemctl list-timers | grep man`.

### The page documents options your command does not have

Cause: you are reading a page for a different implementation or version.

Fix: `man -w` to see the file, `--version` to see the implementation, and prefer the vendor's documentation for that distribution.

### Section confusion between `passwd` the command and the file

Cause: `man passwd` shows the first match, usually section 1.

Fix: include the section: `man 5 passwd`.

## Security notes

- Manual pages are usually trustworthy but ship with the package; a tampered package can ship a tampered page. Verify packages, not prose.
- Do not run commands from a manual page on a production system without reading the whole synopsis; some examples destroy data.
- `man` runs a pager and, for some pages, preprocessors. A malicious `MANPAGER` setting runs arbitrary code; do not inherit environment variables from untrusted sources.

## Who uses this

- System administrators: the manual is the only documentation guaranteed offline.
- DevOps engineers: container images often lack man pages, which is a reason to read them on the host.
- Network engineers: `man 7` pages cover protocols and socket behaviour.
- Security practitioners: `man 5` for configuration formats is faster than searching the web.
- Support staff: reading the SYNOPSIS answers most "what arguments does this take" questions.

## Debian and RHEL differences

| Task | Debian family | RHEL family |
|---|---|---|
| Install manual pages | `man-db`, `manpages` | `man-db`, `man-pages` |
| Rebuild `apropos` database | `sudo mandb` | `sudo mandb` |
| Config file | `/etc/manpath.config` | `/etc/man_db.conf` |

## Exercises

**Beginner.** Use `man -w` on three commands and record which file each page comes from.

**Intermediate.** Find the manual page that documents `/etc/fstab`, and the one that documents the `mount` command. Name both section numbers.

**Challenge.** Use `apropos` to find a command that reports disk usage, then compare its manual page with `info` documentation for the same tool. Note one thing `info` explains better.

## Knowledge check

1. What do sections 1, 5 and 8 of the manual contain?
2. What does `man -w` reveal, and why does it matter?
3. How do you read the page for a file format rather than a command?
4. What builds the database that `apropos` searches?
5. When is `help` the right tool instead of `man`?

## Summary and further reading

Manual pages are organised by section, and the section is part of the reference. `man -w` tells you which implementation you are reading. `apropos` searches descriptions when you know the job but not the name, and `info` often goes deeper for GNU tools.

- man-pages project: <https://www.kernel.org/doc/man-pages/>
- GNU Texinfo documentation: <https://www.gnu.org/software/texinfo/manual/texinfo/>
- `man 7 man-pages` on a Linux system describes the conventions

## Navigation

Previous: [The prompt and command syntax](08-the-prompt-and-command-syntax.md)
Next: [Tab completion, history and shortcuts](10-tab-completion-history-shortcuts.md)
Module: [Module 01 overview](README.md)
