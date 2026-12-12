---
title: A tour of every top-level directory
module: 02
lesson: 02
difficulty: beginner
time: 30 minutes
prerequisites: [02-01]
---

# A tour of every top-level directory

| | |
|---|---|
| Difficulty | Beginner |
| Estimated time | 30 minutes |
| Prerequisites | Lesson 02.01 |

## What you will be able to do

- Describe what each top-level directory holds and what does not belong there.
- Read a directory listing and know whether it is package-managed or administrator-managed.
- Find logs, caches, spools and database files for a given service.
- Tell the difference between a pseudo-filesystem and a directory on disk.

## Why it matters

An application fills `/var` and the machine stops writing logs. A colleague stores a 200 GB backup in `/home` and the nightly job fails. Both problems are about placement, and placement is decided before the incident.

Knowing the map also shortens every investigation: logs are not in `/usr`, databases are not in `/etc`, and sockets are not in `/home`.

## In plain language

Think of the root as a building with named floors. `/etc` is the filing room where the settings live, `/var` is the warehouse where things accumulate, `/usr` is the library of tools, `/home` is the staff room.

When something goes wrong, you walk to the right floor instead of searching the building.

## Technically

Each directory has a purpose and an owner convention:

| Directory | Managed by | Belongs here | Does not belong here |
|---|---|---|---|
| `/etc` | Administrator and packages | Configuration, keytabs, certificates | Data, logs, binaries |
| `/var` | Services | Logs, spools, caches, database files, lock files | Programs |
| `/usr` | Packages | Binaries, libraries, shared documentation | Host-specific configuration |
| `/usr/local` | Administrator | Locally built software | Distribution packages |
| `/opt` | Vendors | Self-contained application trees | System libraries |
| `/srv` | Administrator | Content served to others | Anything not served |
| `/home` | Users | Personal files | Service data |
| `/root` | Root | Root's files and scripts | Anything other users need |
| `/tmp` | Anyone | Short-lived scratch | Anything persistent |
| `/boot` | Packages | Kernel, initramfs, bootloader | Large archives |

`/proc` and `/sys` are **pseudo-filesystems**: the kernel generates their contents in memory. `/dev` is a device filesystem maintained by the kernel and udev. `/run` is tmpfs, recreated at every boot.

A useful distinction when reading a listing: files owned by packages are reproducible and will be restored by reinstalling; files created by an administrator or a service are the ones you must back up. `/etc` and `/var` are where those live.

## Diagram

```mermaid
flowchart LR
    subgraph Read-only and reproducible
    U["/usr/"]
    B["/boot/"]
    end
    subgraph Host identity and state
    E["/etc/"]
    V["/var/"]
    H["/home/"]
    end
    subgraph Kernel views
    P["/proc/"]
    S["/sys/"]
    D["/dev/"]
    R["/run/"]
    end
    U --> P1[Reinstall to restore]
    E --> P2[Back up]
    V --> P2
    H --> P2
```

Backups follow the second column; reinstalling packages restores the first; the third column disappears at reboot.

## Commands

### ls on the directories that matter

Purpose: see how each directory is organised in practice.

```bash
ls /etc | head -8
```

```text
PackageKit
X11
adduser.conf
alternatives
apparmor
apparmor.d
apport
apt
```

Line by line: uppercase names are usually directories from packages (`PackageKit`, `X11`, `apparmor.d`). Lowercase names ending in `.conf` are configuration files. `alternatives` holds the symlink farm that implements `update-alternatives`. No two distributions agree on every entry; the shape does.

```bash
ls /var
```

```text
backups
cache
crash
lib
local
lock
log
mail
opt
run
snap
spool
tmp
```

Line by line: `log` for logs, `lib` for application state, `cache` for rebuildable data, `spool` for queued work such as print jobs, `mail` for local mailboxes, `run` as a compatibility symlink to `/run`. If your `/var` has a `backups` directory, an administrator created it; that is a decision to document, not a standard.

```bash
ls /usr
```

```text
bin
games
include
lib
lib64
libexec
local
sbin
share
src
```

Line by line: `bin` and `sbin` are commands, `include` holds C headers, `lib` and `lib64` libraries, `share` architecture-independent data including documentation, `local` is yours, `src` is for source code where the distribution chooses to keep it.

### df and mount

Purpose: which of these directories are separate filesystems, and which are views.

```bash
df -h / /tmp /run 2>/dev/null
findmnt -n -o TARGET,FSTYPE | head -8
```

`findmnt` prints the real hierarchy: `/` on a disk, `/proc` on `proc`, `/sys` on `sysfs`, `/run` on `tmpfs`. That output answers the pseudo-filesystem question in one screen.

## Files and configuration

| Path | What you will find |
|---|---|
| `/etc/ssh/sshd_config` | SSH server configuration |
| `/etc/systemd/system/` | Local unit files |
| `/var/log/syslog` or `/var/log/messages` | System log text |
| `/var/lib/systemd/` | systemd state |
| `/var/spool/cron/crontabs/` | Per-user crontabs |
| `/run/systemd/` | Runtime state, sockets, pid files |
| `/usr/local/bin/` | Locally installed commands |

## Guided walkthrough

1. Walk the root and note every directory you cannot explain. Use the tour table to resolve each.

   ```bash
   ls -F /
   ```

2. Compare three directories side by side.

   ```bash
   ls /etc | head -5
   ls /var | head -5
   ls /usr | head -5
   ```

3. Find the log for your SSH service.

   ```bash
   ls /var/log | grep -i -E 'auth|syslog|secure'
   ```

4. Find where a database would keep its files.

   ```bash
   ls /var/lib | head -10
   ```

5. Show which directories are separate filesystems.

   ```bash
   findmnt -n -o TARGET,FSTYPE,SIZE | head -10
   ```

6. Check whether your system uses snaps, and note the extra top-level directory.

   ```bash
   ls -d /snap 2>/dev/null || echo "no snap directory"
   ```

## Common mistakes

### A service writes its database into `/etc`

Cause: the vendor's installer used the configuration directory for state.

Fix: move the state to `/var/lib/<app>` and leave a configuration pointing there. Document it, because the next upgrade may recreate the directory.

### Logs fill the root filesystem

Cause: `/var` is on `/` and logging is unbounded.

Fix: separate `/var` at install time, configure rotation, and monitor. Module 06 covers logrotate and the journal.

### Someone puts a 200 GB file in `/home` on a server

Cause: home directories are the obvious place for "my stuff".

Fix: server home directories are for administrators' own tooling; bulk data belongs in `/srv`, `/var` or a dedicated filesystem with a quota.

### Deleting from `/proc` to "free memory"

Cause: `/proc` looks like files with sizes.

Fix: `/proc` is a view. Memory is managed by the kernel and by the processes using it; module 16 covers real measurement.

## Security notes

- `/tmp` and `/var/tmp` are writable by all users: create files with `mktemp`, and never follow a predictable path.
- `/home` on a server may contain SSH keys and history; restrict permissions and back it up accordingly.
- `/usr/local` and `/opt` are common persistence locations for attackers because package verification does not cover them. Module 13 covers integrity monitoring.
- `/run` holds sockets and pid files; a stale socket in `/run` after a crash is a common cause of "service will not start".

## Who uses this

- System administrators: placement decisions prevent most capacity incidents.
- DevOps engineers: container images replicate this layout, and volumes map onto `/var/lib`.
- Network engineers: appliances trim the tree but keep `/etc` and `/var` conventions.
- Security practitioners: writable or unverified directories are standard findings.
- Support staff: knowing that logs live in `/var/log` answers half of all requests.

## Debian and RHEL differences

| Item | Debian family | RHEL family |
|---|---|---|
| System log | `/var/log/syslog` | `/var/log/messages` |
| Authentication log | `/var/log/auth.log` | `/var/log/secure` |
| Cron spool | `/var/spool/cron/crontabs` | `/var/spool/cron` |
| Local software | `/usr/local` | `/usr/local` and `/opt` conventions |

## Exercises

**Beginner.** List `/etc`, `/var` and `/usr` and write one sentence on the purpose of each entry in the first five lines of `/etc`.

**Intermediate.** Find the three largest directories under `/var` and explain what each holds.

**Challenge.** A vendor insists on installing into `/opt/app` with logs in `/opt/app/logs`. List two risks and write the paragraph you would add to the runbook so the next administrator is not surprised.

## Knowledge check

1. Which directory holds host-specific configuration, and which holds state?
2. Why is `/usr` safe to share between hosts but `/etc` is not?
3. What is a pseudo-filesystem, and which three are on every Linux system?
4. Where would you look for a service's database files?
5. What is the difference between `/opt` and `/usr/local`?

## Summary and further reading

The top-level layout separates the reproducible (`/usr`, `/boot`) from the host-specific (`/etc`, `/var`, `/home`) and the generated (`/proc`, `/sys`, `/dev`, `/run`). Back up the middle column, rebuild the first, and never treat the third as storage.

- `man 7 file-hierarchy` on a Linux system
- systemd file hierarchy: <https://www.freedesktop.org/software/systemd/man/latest/file-hierarchy.html>
- FHS 3.0: <https://refspecs.linuxfoundation.org/FHS_3.0/fhs/index.html>

## Navigation

Previous: [The Filesystem Hierarchy Standard](01-the-filesystem-hierarchy-standard.md)
Next: [Absolute and relative paths](03-absolute-and-relative-paths.md)
Module: [Module 02 overview](README.md)
