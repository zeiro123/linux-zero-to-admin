---
title: umask and default permissions
module: 05
lesson: 05
difficulty: beginner
time: 20 minutes
prerequisites: [05-04]
---

# umask and default permissions

| | |
|---|---|
| Difficulty | Beginner |
| Estimated time | 20 minutes |
| Prerequisites | Lesson 05.04 |

## What you will be able to do

- Explain how umask subtracts from the base permissions.
- Read `umask` output and predict the mode of a new file and directory.
- Set a umask for a user, a session and a service.
- Explain why 077 is stricter than 022 and what it breaks.

## Why it matters

Every file created on the system gets its mode from the process's umask. A service started from a shell with a lax umask creates world-readable configuration files; a cron job with a strict umask cannot create the directories it needs.

Umask is invisible in the file listing, which is why it is the usual root cause of "why is this file 666".

## In plain language

New files start from 666 and new directories from 777. The umask removes bits from that starting point.

A umask of 022 removes write for group and other, leaving 644 for files and 755 for directories.

## Technically

The kernel applies the umask when a file is created: `mode & ~umask`. The base is chosen by the creating program: `open()` usually passes 0666, `mkdir()` passes 0777.

| umask | Files | Directories |
|---|---|---|
| 022 | 644 | 755 |
| 002 | 664 | 775 |
| 027 | 640 | 750 |
| 077 | 600 | 700 |

The umask is inherited by child processes, so it propagates from a login shell to everything it starts. A systemd service can set its own with `UMask=`.

## Diagram

```mermaid
flowchart LR
    B[Base 666 or 777] --> M{umask bits}
    M -->|removed| R[Final mode: base AND NOT umask]
    R --> F[644 or 755 with umask 022]
```

The umask only removes bits; it never adds them.

## Commands

### Reading and applying

```bash
umask
touch umask-file
mkdir umask-dir
ls -ld umask-file umask-dir
```

```text
0022
drwxr-xr-x 2 root root 4096 Dec 12 19:27 umask-dir
-rw-r--r-- 1 root root    0 Dec 12 19:27 umask-file
```

Line by line: `0022` is the typical root umask. The file became `644` and the directory `755`, which is 666 and 777 with the write bits for group and other removed.

### Changing it

```bash
umask 077
touch private-file; ls -l private-file
umask 022
```

Line by line: with 077 the file is `600`: all group and other bits removed. That is the correct setting for a directory of keys.

## Files and configuration

| Location | Scope |
|---|---|
| `~/.bashrc`, `~/.profile` | Per-user interactive shells |
| `/etc/profile`, `/etc/bashrc` | System-wide shells |
| `/etc/login.defs` | `UMASK` for login |
| systemd unit `UMask=` | Per-service |
| `/etc/systemd/system.conf` | Default for services |

## Guided walkthrough

1. Read and interpret the current umask.

   ```bash
   umask; umask -S
   ```

2. Prove the arithmetic.

   ```bash
   (umask 027; touch /tmp/u27; mkdir /tmp/d27; ls -ld /tmp/u27 /tmp/d27)
   ```

3. Show that the umask is inherited.

   ```bash
   (umask 077; bash -c 'touch /tmp/inherited; ls -l /tmp/inherited')
   ```

4. Find a service's umask.

   ```bash
   systemctl show -p UMask ssh 2>/dev/null || echo "no systemd in this environment"
   ```

## Common mistakes

### Files are 666 after a deployment

Cause: the process runs with umask 000, often from a misconfigured service or container.

Fix: set `UMask=027` or `022` in the unit, or `umask 022` in the entrypoint script.

### A service cannot create its directories

Cause: umask 077 combined with a directory the service must share.

Fix: choose a umask that matches the requirement, or set the mode explicitly after creation.

### umask 022 on a server with sensitive data

Cause: copied from a desktop default.

Fix: 027 or 077 for data directories, with group ownership for the team that needs access.

## Security notes

- A umask of 000 or 002 in a privileged context creates world-writable files.
- `~/.ssh` should be 700 and keys 600 regardless of umask; check after creating.
- systemd `UMask=` is the reliable way to fix a service, because the shell environment is not involved.
- Umask does not affect files copied with `cp -p` or extracted from archives, which preserve their stored modes.

## Who uses this

- System administrators: default file modes across the fleet.
- DevOps engineers: container entrypoints and CI jobs set their own umask.
- Network engineers: appliance file defaults.
- Security practitioners: world-readable configuration is a common finding.
- Support staff: "why is this file 666" is a umask question.

## Debian and RHEL differences

| Item | Debian family | RHEL family |
|---|---|---|
| Default user umask | 022 | 002 on some desktop profiles |
| `/etc/login.defs` `UMASK` | 022 | 022 |
| systemd default | 0022 | 0022 |

## Exercises

**Beginner.** Predict and then verify the file and directory modes for umask 027.

**Intermediate.** Show that a subshell's umask does not affect the parent, and explain why.

**Challenge.** A service must create files readable by a group but not by others, and directories traversable by that group. State the umask and the one case where it is not enough.

## Knowledge check

1. What base modes do files and directories start from?
2. How is the final mode calculated?
3. What does umask 077 produce?
4. Where would you set a umask for a service?
5. Why does umask not affect `cp -p`?

## Summary and further reading

The umask removes bits from 666 and 777 at creation time and is inherited by children. Set it per user, per service, or in `login.defs`; remember that copies and archives bypass it.

- `man 2 umask`, `man 5 login.defs`, `man 5 systemd.exec` (UMask)

## Navigation

Previous: [chmod, chown and chgrp](04-chmod-chown-chgrp.md)
Next: [SUID](06-suid.md)
Module: [Module 05 overview](README.md)
