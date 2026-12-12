---
title: SGID
module: 05
lesson: 07
difficulty: intermediate
time: 20 minutes
prerequisites: [05-06]
---

# SGID

| | |
|---|---|
| Difficulty | Intermediate |
| Estimated time | 20 minutes |
| Prerequisites | Lesson 05.06 |

## What you will be able to do

- Explain what SGID does on a file and what it does on a directory.
- Build a shared directory where new files inherit the group.
- Show why the inherited group matters more on directories than SGID on binaries.
- Set and clear the bit without breaking the directory.

## Why it matters

A team shares a project directory. Files created there belong to whoever made them and to their personal group, so colleagues cannot edit each other's work despite both being in the project group. SGID on the directory fixes it, and nothing else does.

That one bit is the difference between a shared directory that works and one that produces a permission ticket every week.

## In plain language

On a file, SGID means "run with the file's group". On a directory, it means "new files here belong to this directory's group, not the creator's".

The second use is the common one.

## Technically

- **File SGID**: the process gains the file's group as effective GID at execution; used by a few tools.
- **Directory SGID**: new entries inherit the directory's group, and new subdirectories inherit both the group and the SGID bit.

It appears as `s` in the group's execute position: `drwxrwsr-x`.

Without it, a file created in a shared directory takes the creator's primary group, which is the failure mode this lesson fixes.

## Diagram

```mermaid
flowchart LR
    A[alice, primary group alice] --> C[creates file in /srv/lab/dir]
    C --> G{directory SGID?}
    G -->|yes| D[group dev, inherited]
    G -->|no| E[group alice, creator's primary]
```

Same action, two outcomes, decided by one bit on the directory.

## Commands

### Setting it

```bash
chmod 2775 /srv/lab/dir
chown :dev /srv/lab/dir
ls -ld /srv/lab/dir
```

```text
drwxrwsr-x 2 root dev 4096 Dec 12 19:27 /srv/lab/dir
```

Line by line: `2775` sets SGID plus `rwxrwxr-x`; the `s` in the group position confirms it; the group is `dev`.

### Proven by a new file

```bash
su - alice -c 'touch /srv/lab/dir/alice-file'
ls -l /srv/lab/dir/alice-file
```

```text
-rw-r--r-- 1 alice dev 0 Dec 12 19:27 /srv/lab/dir/alice-file
```

Line by line: alice's primary group is `dev` here, so the test is not conclusive on its own; the group column matching the directory's group, plus the `s` on the directory, is the evidence. On a system where users have private groups, the same file would otherwise show `alice alice`.

### Clearing it

```bash
chmod g-s /srv/lab/dir; ls -ld /srv/lab/dir
chmod g+s /srv/lab/dir
```

Line by line: `g-s` removes the bit; new files then follow the creator's primary group again.

## Files and configuration

| Mode | Meaning |
|---|---|
| `2775` | SGID, group write, others read and traverse |
| `2770` | SGID, no access for others |
| `g+s` | symbolic form |
| `g-s` | remove |

## Guided walkthrough

1. Create a shared directory owned by a group.

   ```bash
   sudo mkdir -p /srv/team; sudo groupadd -f team; sudo chgrp team /srv/team; sudo chmod 2770 /srv/team
   ls -ld /srv/team
   ```

2. Add a user to the group and create a file.

   ```bash
   sudo usermod -aG team alice; su - alice -c 'touch /srv/team/a.txt' 2>/dev/null || sudo -u alice touch /srv/team/a.txt
   ls -l /srv/team/a.txt
   ```

3. Remove SGID and repeat with a second file.

   ```bash
   sudo chmod g-s /srv/team; sudo -u alice touch /srv/team/b.txt; ls -l /srv/team/b.txt
   ```

4. Restore it.

   ```bash
   sudo chmod g+s /srv/team
   ```

## Common mistakes

### Files in a shared directory belong to the wrong group

Cause: SGID not set, or the user's primary group differs.

Fix: `chmod g+s` on the directory; existing files need `chgrp -R` or a `find` pass.

### New subdirectories lose the bit

Cause: it was set on files only, or the mode was applied with `chmod -R 775` which clears the special bit.

Fix: set it on the directory; with SGID on a directory, subdirectories inherit it automatically.

### Client cannot write despite group membership

Cause: the user has not logged in since being added, or the directory is not group-writable.

Fix: new session, and mode `2770` or `2775` as appropriate.

## Security notes

- SGID directories make group membership meaningful; audit who is in that group, because access is now shared.
- A group-writable directory without sticky lets members delete each other's files; consider `3770` (SGID plus sticky).
- SGID on a binary runs with a group privilege; rare, but it is a privilege escalation surface like SUID.
- `chmod -R` often clears special bits; verify after any recursive change.

## Who uses this

- System administrators: shared project directories.
- DevOps engineers: deployment directories shared between a deploy user and a service group.
- Network engineers: shared configuration areas on appliances.
- Security practitioners: group-writable directories are an access-control finding.
- Support staff: "we cannot edit each other's files" is the SGID question.

## Debian and RHEL differences

| Item | Debian family | RHEL family |
|---|---|---|
| `USERGROUPS_ENAB` | yes | yes |
| Group-writable `/home` shares | uncommon | uncommon |
| Default SGID on directories | none | none |

## Exercises

**Beginner.** Set SGID on a directory, create a file inside, and explain the group column.

**Intermediate.** Show that removing SGID changes the group of newly created files.

**Challenge.** Design a shared directory for a team of five where members may create and edit but not delete each other's files. State the mode, the group, and why two special bits are involved.

## Knowledge check

1. What does SGID do on a file?
2. What does it do on a directory?
3. How does it appear in `ls -l`?
4. Why do subdirectories inherit it?
5. Why might a group-writable directory also need the sticky bit?

## Summary and further reading

SGID on a directory makes new files inherit its group, which is how shared directories work. On a file it runs with the file's group, which is rare. `chmod 2770` plus the right group membership solves the common case.

- `man 1 chmod`, `man 2 chmod`
- `man 5 systemd.exec` for `Group=` on services

## Navigation

Previous: [SUID](06-suid.md)
Next: [The sticky bit](08-sticky-bit-and-shared-directories.md)
Module: [Module 05 overview](README.md)
