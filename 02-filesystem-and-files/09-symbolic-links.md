---
title: Symbolic links
module: 02
lesson: 09
difficulty: beginner
time: 25 minutes
prerequisites: [02-08]
---

# Symbolic links

| | |
|---|---|
| Difficulty | Beginner |
| Estimated time | 25 minutes |
| Prerequisites | Lesson 02.08 |

## What you will be able to do

- Create relative and absolute symbolic links and say which to prefer.
- Explain what a symlink stores and why it can dangle.
- Resolve a link chain and detect a loop.
- Recognise the places distributions rely on symlinks, and the ones that break after a move.

## Why it matters

A web application is moved, and every configuration symlink breaks because they were absolute and the path changed. A release directory strategy uses a `current` symlink to switch versions atomically, and a tool that follows links instead of replacing them turns a rollout into a partial deploy.

Symlinks are the standard mechanism for version switching, alternatives, library compatibility and configuration management.

## In plain language

A hard link is a second label on the same drawer. A symbolic link is a note that says "the thing you want is over there".

Move the drawer and the note still points at the old place. That is a dangling link: the note is valid, the destination is not.

## Technically

A symbolic link is a small file whose content is a path. Its inode is separate from the target's. Following it is done by the kernel at lookup time, subject to a limit (typically 40) to stop loops.

If the stored path is **absolute**, the link works from anywhere but breaks if the target tree moves. If it is **relative**, the link is resolved from the directory containing the link, so it survives moving the parent directory together, which is why relative links are preferred inside a tree.

Operations differ on links: `rm` removes the link, never the target. `cp` follows by default; `cp -P` or `cp -d` copies the link itself. `ls -l` shows the link and its target; `readlink` prints the stored path; `readlink -f` resolves to a physical path.

## Diagram

```mermaid
flowchart LR
    L["shared/report-link (inode 45060)"] -->|stores the target path| T["docs/report.txt (inode 45055)"]
    T --> D[Data blocks]
    B["shared/broken -> /nonexistent/missing.txt"] -.->|target absent| X[No such file or directory]
```

The link has its own inode and its own size, which is the length of the stored path.

## Commands

### ln -s

```bash
cd ~/lab/fs
ln -s ../docs/report.txt shared/report-link
ls -l shared/report-link
```

```text
lrwxrwxrwx 1 student student 18 Dec 12 20:21 shared/report-link -> ../docs/report.txt
```

Line by line: the first character `l` marks a symbolic link. The mode is `777` by convention and meaningless: permissions on a symlink are ignored on Linux; the target's permissions decide access. `18` is the byte length of the stored path, not the target's size. The arrow shows the content.

### readlink

```bash
readlink shared/report-link
readlink -f shared/report-link
```

```text
../docs/report.txt
/home/student/lab/fs/docs/report.txt
```

Line by line: the first prints the stored path exactly. `-f` resolves every link and returns a canonical absolute path, which is what a script should use before comparing or storing a path.

### A dangling link

```bash
ln -s /nonexistent/missing.txt shared/broken
ls -l shared/broken
cat shared/broken
```

```text
lrwxrwxrwx 1 student student 24 Dec 12 20:21 shared/broken -> /nonexistent/missing.txt
cat: shared/broken: No such file or directory
```

Line by line: creating the link succeeded because `ln` does not require the target to exist. `cat` fails at lookup time with the target's error, which is why the message names the link but says the file does not exist.

## Files and configuration

| Situation | Conventional choice |
|---|---|
| Inside a tree that may move | Relative link |
| From `/usr/bin` to `/opt` | Absolute link |
| Version switching | `current -> releases/2026-12-12` |
| Alternatives system | `/etc/alternatives` managed by `update-alternatives` |
| Library compatibility | `/lib/x86_64-linux-gnu/libfoo.so.1 -> libfoo.so.1.2.3` |

## Guided walkthrough

1. Create a relative link and a dangling one.

   ```bash
   ln -s ../docs/report.txt ~/lab/fs/shared/rel-link
   ln -s /nonexistent/missing.txt ~/lab/fs/shared/broken
   ls -l ~/lab/fs/shared
   ```

2. Resolve both.

   ```bash
   readlink ~/lab/fs/shared/rel-link
   readlink -f ~/lab/fs/shared/rel-link
   readlink -f ~/lab/fs/shared/broken || echo "unresolvable"
   ```

3. Show that deleting the link leaves the target intact.

   ```bash
   rm ~/lab/fs/shared/rel-link
   ls ~/lab/fs/docs/report.txt
   ```

4. Show that copying follows the link by default.

   ```bash
   cp ~/lab/fs/shared/report-link /tmp/followed.txt
   cp -P ~/lab/fs/shared/report-link /tmp/kept-link
   file /tmp/followed.txt /tmp/kept-link
   ```

5. Find broken links in a tree.

   ```bash
   find ~/lab/fs -xtype l
   ```

## Common mistakes

### A link works in one directory and not another

Cause: a relative link resolved from a different working directory than expected.

Fix: relative links are resolved from the link's own directory, not your shell's. Check with `readlink -f`.

### `Too many levels of symbolic links`

Cause: a loop, for example `a -> b` and `b -> a`.

Fix: find it with `namei -l <path>`, which prints each component and its resolution.

### `cp` copied the target, not the link

Cause: `cp` follows links by default.

Fix: `cp -P` or `cp -a` to preserve the link; `rsync -l` for the same in `rsync`.

### Permissions "do not work" on a symlink

Cause: `chmod` on a symlink changes the target on most systems, and the link's own mode is ignored.

Fix: change the target's permissions, or use `chmod -h` where supported to change the link itself.

## Security notes

- A symlink in a world-writable directory can redirect a privileged write to a file the attacker chooses; this is the classic symlink race, mitigated by `fs.protected_symlinks` and by using `O_NOFOLLOW` or `mktemp`.
- Following links during a backup or archive can pull in files from outside the tree, including `/etc/shadow` if the tool runs as root.
- `tar` and `rsync` have options to refuse links that escape the tree; use them when archiving untrusted content.
- A symlinked configuration file is a convenient attack persistence mechanism; integrity monitoring should record link targets.

## Who uses this

- System administrators: version switching, alternatives, configuration sharing.
- DevOps engineers: `current` symlinks for atomic deploys, and image layers built on links.
- Network engineers: vendor appliances use links for firmware slots.
- Security practitioners: symlink attacks and link-target auditing.
- Support staff: "the file exists but the program cannot find it" is often a dangling link.

## Debian and RHEL differences

| Item | Debian family | RHEL family |
|---|---|---|
| Alternatives system | `update-alternatives` | `alternatives` |
| Protected symlinks | Enabled by default | Enabled by default |
| `/usr` merge links | Yes | Yes |

## Exercises

**Beginner.** Create a relative and an absolute symlink to the same file, move the tree one level up, and see which still works.

**Intermediate.** Create a link loop, observe the error, and diagnose it with `namei -l`.

**Challenge.** Design a release layout with `releases/` and a `current` symlink. Write the four commands to deploy a new release, switch to it and roll back, and state one thing that could go wrong mid-switch.

## Knowledge check

1. What does a symlink store, and what is its size?
2. Why are permissions on a symlink ignored?
3. When is a relative link better than an absolute one?
4. What does `readlink -f` do that `readlink` does not?
5. What protects against the symlink race in `/tmp`?

## Summary and further reading

A symbolic link is a small file containing a path, resolved at lookup time. It can dangle, it can loop, and its permissions are decorative. Prefer relative links inside a tree, absolute links across trees, and resolve with `readlink -f` in scripts.

- `man 2 symlink`, `man 7 symlink`, `man 1 readlink`
- GNU coreutils `ln`: <https://www.gnu.org/software/coreutils/manual/html_node/ln-invocation.html>
- `man 2 path_resolution` for lookup rules

## Navigation

Previous: [Hard links](08-hard-links.md)
Next: [Inodes and how files are stored](10-inodes-and-how-files-are-stored.md)
Module: [Module 02 overview](README.md)
