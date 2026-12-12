---
title: rwx on directories
module: 05
lesson: 02
difficulty: beginner
time: 20 minutes
prerequisites: [05-01]
---

# rwx on directories

| | |
|---|---|
| Difficulty | Beginner |
| Estimated time | 20 minutes |
| Prerequisites | Lesson 05.01 |

## What you will be able to do

- Explain what read, write and execute mean on a directory.
- Predict why a user can list a directory but not open a file inside it.
- Choose modes for shared directories deliberately.
- Recognise the combination that lets someone delete a file they cannot read.

## Why it matters

The classic support case: "I can see the file but I cannot open it". The file is fine; the directory grants read but not execute. Nothing in the file's own mode explains it, so people change the file's permissions repeatedly and nothing helps.

Understanding directories also explains why deleting a file does not require permission on the file at all.

## In plain language

On a directory, read means you may list the names inside. Execute means you may walk through it to reach what is inside. Write means you may create, rename or delete entries.

Names, path, and entries: three different permissions.

## Technically

| Bit | Meaning on a directory |
|---|---|
| `r` | List the entries (names) |
| `x` | Traverse: access entries by name, `cd` into it |
| `w` | Create, delete, rename entries |

They are independent in surprising ways:

- `r` without `x`: you can list names but cannot open anything by name.
- `x` without `r`: you can open a file if you know its exact name, but cannot list.
- `w` without `x`: you can create nothing useful, because creation requires traversal.
- `w` on a directory lets you delete any entry, even one you cannot read, which is why the sticky bit exists (lesson 05.08).

## Diagram

```mermaid
flowchart LR
    D["dir mode 744 (r-- for others)"] --> R[ls: names visible]
    D --> X[cat file: denied]
    D2["dir mode 711 (--x)"] --> R2[ls: denied]
    D2 --> X2[cat known/name: allowed]
```

Read shows the names; execute opens the door.

## Commands

### The demonstration

```bash
mkdir -p /srv/rx; echo data > /srv/rx/inner.txt; chmod 744 /srv/rx
su - bob -c 'ls /srv/rx'
su - bob -c 'cat /srv/rx/inner.txt'
```

```text
inner.txt
cat: /srv/rx/inner.txt: Permission denied
```

Line by line: mode 744 gives others read but not execute. `ls` succeeds because read lists names; `cat` fails because opening a file needs traversal. Granting `755` fixes it, and the same command then prints `data`.

### Seeing a directory's own mode

```bash
ls -ld /srv/rx
stat -c '%A %a %U:%G %n' /srv/rx
```

Line by line: `ls -ld` shows the directory itself rather than its contents; the leading `d` distinguishes it. `stat -c` prints the mode in both forms and the owner.

## Files and configuration

| Mode | Effect for a group | Typical use |
|---|---|---|
| 750 | list, traverse, create | shared team directory, no outsiders |
| 755 | list and traverse, no create | public read directory |
| 711 | traverse only | home directories on some systems |
| 700 | private | home directories |

## Guided walkthrough

1. Create the directory and file as root, then set 744.

   ```bash
   sudo mkdir -p /srv/demo; echo x | sudo tee /srv/demo/f >/dev/null; sudo chmod 744 /srv/demo
   ```

2. As another user, list and then try to read.

   ```bash
   sudo -u nobody ls /srv/demo
   sudo -u nobody cat /srv/demo/f
   ```

3. Change to 755 and repeat.

   ```bash
   sudo chmod 755 /srv/demo; sudo -u nobody cat /srv/demo/f
   ```

4. Show that execute without read allows a known path.

   ```bash
   sudo chmod 711 /srv/demo; sudo -u nobody cat /srv/demo/f; sudo -u nobody ls /srv/demo
   ```

## Common mistakes

### Fixing a directory problem by changing the file

Cause: the error names the file, so the file looks guilty.

Fix: `namei -l /path/to/file` shows the mode of every component.

### `Permission denied` on `cd`

Cause: no execute on the directory.

Fix: add `x` for the group or user; read is not required to `cd`.

### A shared directory where users cannot delete their own files

Cause: the directory is not writable by them.

Fix: write on the directory is what allows deletion; then add the sticky bit to protect other users' files.

## Security notes

- Write on a directory is enough to replace a file, even one you cannot read: the classic "swap the binary" attack if a privileged process runs it later.
- Execute-only directories protect names while allowing known paths; useful for home directories on shared systems.
- Never make a system directory world-writable, even briefly.
- A directory writable by a group and read by others allows denial of service by filling it.

## Who uses this

- System administrators: shared project directories and home directory policies.
- DevOps engineers: deployment directories need write for the deploy user and traverse for the service.
- Network engineers: configuration directories on appliances follow the same rules.
- Security practitioners: writable directories in privileged paths are escalation points.
- Support staff: this lesson resolves the most common "cannot open" ticket.

## Debian and RHEL differences

| Item | Debian family | RHEL family |
|---|---|---|
| Home directory mode | 755 by default | 700 by default |
| `/tmp` mode | 1777 | 1777 |
| `adduser` home mode | `DIR_MODE` in `/etc/adduser.conf` | 700 |

## Exercises

**Beginner.** Show, with two commands, the difference between read and execute on a directory.

**Intermediate.** Create a directory that lets a group traverse but not list, and demonstrate both behaviours.

**Challenge.** A shared directory must allow a team to create files but prevent them deleting each other's. State the mode, the directory ownership, and why two bits are needed.

## Knowledge check

1. What does read mean on a directory?
2. What does execute mean?
3. Why can you list a directory but not read a file in it?
4. What does write on a directory permit besides creating files?
5. Why does execute-only exist?

## Summary and further reading

On a directory, read lists, execute traverses, write creates and deletes. The file's own mode is only half the answer; the path decides the rest.

- `man 1 chmod`, `man 7 path_resolution`
- `man 1 namei`

## Navigation

Previous: [rwx on files](01-rwx-on-files.md)
Next: [Symbolic and numeric modes](03-symbolic-and-numeric-modes.md)
Module: [Module 05 overview](README.md)
