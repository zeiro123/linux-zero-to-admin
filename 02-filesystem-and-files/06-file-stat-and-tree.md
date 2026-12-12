---
title: file, stat and tree
module: 02
lesson: 06
difficulty: beginner
time: 25 minutes
prerequisites: [02-05]
---

# file, stat and tree

| | |
|---|---|
| Difficulty | Beginner |
| Estimated time | 25 minutes |
| Prerequisites | Lesson 02.05 |

## What you will be able to do

- Identify a file's type by its content, not its name.
- Read every field of `stat` and say what each timestamp means.
- Print just the field you need in a script.
- Draw a directory tree and control its depth.

## Why it matters

A file called `backup.sql` that is actually an empty gzip stream cost a team a day of incident response. A file dated tomorrow because of a clock problem invalidated a timeline. A tree that was three levels deeper than the documentation explained why a deploy failed.

`file` answers "what is this", `stat` answers "what happened to it and when", and `tree` answers "what shape is this".

## In plain language

Names lie. A `.jpg` can be text; a `.log` can be compressed. `file` opens the file and looks at its content to tell you what it really is.

`stat` is the file's identity card: size, owner, permissions and four timestamps. `tree` draws the folder structure as a diagram.

## Technically

`file` reads the first bytes and compares them with a database of **magic numbers**, then may inspect the content further (for example to identify a text encoding or a compressed stream). It does not trust the extension.

`stat` reports the inode's metadata: size, blocks allocated, block size, device, inode number, link count, mode, owner, group, and four timestamps:

| Timestamp | Abbreviation | Changes when |
|---|---|---|
| Access | atime | The file is read (with `relatime`, less often than every read) |
| Modify | mtime | The file's contents change |
| Change | ctime | The inode's metadata changes: permissions, owner, link count, rename |
| Birth | btime | The file was created, where the filesystem records it |

`ctime` cannot be set by `touch`; it is the one an investigator trusts most, because it reflects metadata changes the file system recorded.

## Diagram

```mermaid
flowchart TD
    F[file report.txt] --> M[Read magic bytes]
    M --> D[Compare with magic database]
    D --> R[ASCII text]
    S[stat report.txt] --> I[Inode metadata]
    I --> T1[atime: last read]
    I --> T2[mtime: contents changed]
    I --> T3[ctime: metadata changed]
    I --> T4[btime: created]
```

`file` reads content; `stat` reads metadata. Neither changes the file, though reading may update atime.

## Commands

### file

```bash
file docs/report.txt images/logo.bin shared/report-link
```

```text
docs/report.txt:    ASCII text
images/logo.bin:    data
shared/report-link: symbolic link to ../docs/report.txt
```

Line by line: `ASCII text` means the content is printable ASCII with no binary bytes. `data` is `file`'s honest answer when it recognises nothing, which is correct for 2048 zero bytes. The third line follows the link and reports the target, without following into its content.

### stat

```bash
stat docs/report.txt
```

```text
  File: docs/report.txt
  size: 29        	Blocks: 8          IO Block: 4096   regular file
Device: 8,80    	Inode: 45055       Links: 2
Access: (0640/-rw-r-----)  Uid: ( 1000/student)   Gid: ( 1000/student)
Access: 2026-12-12 20:21:45.635348692 +0200
Modify: 2026-12-12 20:21:45.635348692 +0200
Change: 2026-12-12 20:21:45.651348687 +0200
 Birth: 2026-12-12 20:21:45.635348692 +0200
```

Line by line: `size: 29` is the apparent size in bytes. `Blocks: 8` is 512-byte blocks allocated, so 4096 bytes on disk, because the filesystem allocates in 4K units. `IO Block: 4096` is the preferred I/O size. `Device: 8,80` is major and minor numbers. `Inode: 45055` identifies the file within the filesystem. `Links: 2` means two names point at this inode, which is the hard link from lesson 02.08. The four timestamps differ by milliseconds here because the file was just created; `Change` is later than `Modify` because creating the hard link changed metadata.

### stat -c

```bash
stat -c '%n %s bytes %a %U:%G' docs/*
```

```text
docs/notes.md 6 bytes 644 student:student
docs/report-hard.txt 29 bytes 640 student:student
docs/report.txt 29 bytes 640 student:student
```

Line by line: `%n` name, `%s` size, `%a` permissions in octal, `%U` and `%G` owner and group names. This format is what you want in scripts; parsing the default output with `awk` breaks when the locale changes.

### tree

```bash
tree -L 2 ~/lab/fs
```

`tree` is not installed by default on Ubuntu. Install it with `sudo apt install tree` or use `find` instead:

```bash
find ~/lab/fs -maxdepth 2 | sort
```

The `find` output is flat but complete, and it is available everywhere. `tree -a` includes hidden files, `-d` only directories, `-L` limits depth, `-h` adds sizes.

## Files and configuration

| Path | Purpose |
|---|---|
| `/usr/share/misc/magic.mgc` | Compiled magic database used by `file` |
| `/etc/magic` | Local additions |
| inode | Holds size, mode, owner, timestamps, block pointers |

## Guided walkthrough

1. Identify three files by content.

   ```bash
   file ~/lab/fs/docs/report.txt ~/lab/fs/images/logo.bin ~/lab/fs/shared/report-link
   ```

2. Read a full `stat` and name each timestamp.

   ```bash
   stat ~/lab/fs/docs/report.txt
   ```

3. Change the mode and watch `Change` update while `Modify` does not.

   ```bash
   stat -c '%n %y %z' ~/lab/fs/docs/notes.md
   chmod 600 ~/lab/fs/docs/notes.md
   stat -c '%n %y %z' ~/lab/fs/docs/notes.md
   ```

4. Produce a script-friendly listing.

   ```bash
   stat -c '%n %s %a' ~/lab/fs/docs/*
   ```

5. Draw the tree with `find` and compare with `tree` if installed.

   ```bash
   find ~/lab/fs -maxdepth 2 -type d | sort
   ```

## Common mistakes

### Trusting an extension

Cause: `.csv` files that are actually HTML error pages, or `.gz` files that are empty.

Fix: `file` before you parse anything. Automated pipelines should check the type they received.

### Confusing mtime with ctime

Cause: both look like "when the file changed".

Fix: mtime is content, ctime is metadata. `touch -d` changes mtime and ctime, and never btime.

### `stat: cannot statx ... No such file or directory`

Cause: a path typo or a file that was removed, common in scripts iterating a list.

Fix: check the path and the working directory; in scripts, test with `[ -e "$f" ]` before using it.

### `tree: command not found`

Cause: not installed on minimal systems.

Fix: install it, or use `find ... | sort`, which is always available.

## Security notes

- Timestamps can be changed with `touch` and with tools that rewrite files; ctime is harder to forge but not impossible. Do not treat mtime alone as evidence.
- `file` reads file content, which can be a trigger for a malicious file on an automounted share; analyse suspicious files in an isolated environment.
- `stat` on a file you do not own reveals metadata but not content; permissions still decide what you can read.

## Who uses this

- System administrators: diagnose "the file is there but the service cannot read it".
- DevOps engineers: verify artefacts by type and checksum before deploying.
- Network engineers: inspect configuration files copied from appliances.
- Security practitioners: timeline analysis depends on understanding atime, mtime and ctime.
- Support staff: `file` settles "why will it not open" quickly.

## Debian and RHEL differences

| Item | Debian family | RHEL family |
|---|---|---|
| `tree` package | `tree` | `tree` |
| Magic database | `/usr/share/misc/magic.mgc` | `/usr/share/misc/magic.mgc` |
| `stat` availability | coreutils | coreutils |

## Exercises

**Beginner.** Run `file` on five files of different types and record the answers, including one file with a misleading extension.

**Intermediate.** Change a file's permissions and prove which timestamps changed and which did not.

**Challenge.** A backup contains a file whose mtime is later than the backup run. Explain how that is possible, what you would check first, and which timestamp you would trust.

## Knowledge check

1. What does `file` use to identify content?
2. What are the four timestamps, and what changes each?
3. What does the link count in `stat` mean?
4. Why is `stat -c` better than parsing the default output in a script?
5. Why might `tree` be absent?

## Summary and further reading

`file` reads content, `stat` reads metadata, `tree` shows shape. Between them they answer "what is this", "when did it change" and "what does the layout look like", which is most of an investigation.

- libmagic and `file`: <https://www.darwinsys.com/file/>
- GNU coreutils `stat`: <https://www.gnu.org/software/coreutils/manual/html_node/stat-invocation.html>
- `man 1 tree` if installed

## Navigation

Previous: [mkdir, touch, cp, mv and rm](05-mkdir-touch-cp-mv-rm.md)
Next: [Wildcards and brace expansion](07-wildcards-and-brace-expansion.md)
Module: [Module 02 overview](README.md)
