---
title: systemd as PID 1
module: 06
lesson: 04
difficulty: beginner
time: 20 minutes
prerequisites: [06-03]
---

# systemd as PID 1

| | |
|---|---|
| Difficulty | Beginner |
| Estimated time | 20 minutes |
| Prerequisites | Lesson 06.03 |

## What you will be able to do

- Describe what PID 1 is responsible for beyond starting services.
- Read `systemctl is-system-running` and the state names.
- Explain units, targets and the dependency model at a high level.
- Recognise when a system is degraded rather than healthy.

## Why it matters

Modern Linux boots into systemd, and almost every operational command (`systemctl`, `journalctl`, `loginctl`, `timedatectl`) talks to it. Knowing that PID 1 is the service manager explains why killing it reboots the machine and why service state is not just a PID.

## In plain language

PID 1 is the first process and the parent of everything. systemd takes that role and uses it to start services in parallel, track their state, and clean up after them.

## Technically

systemd:

- starts units in dependency order with parallelism
- supervises processes, restarts failed ones per `Restart=`
- acts as the cgroup manager, so every service gets its own cgroup
- adopts orphaned processes and reaps zombies
- provides sockets, timers, mounts, devices and targets as units

`systemctl is-system-running` returns `running`, `degraded`, `starting`, `maintenance` or `offline`. `degraded` means at least one unit failed.

## Diagram

```mermaid
flowchart TD
    S[systemd PID 1] --> A[Service units]
    S --> B[Socket units]
    S --> C[Timer units]
    S --> D[Mount and device units]
    A --> T[targets group them]
```

Everything is a unit, and targets order the groups.

## Commands

### State and units

```bash
systemctl is-system-running
systemctl list-units --type=service --no-pager --no-legend | head -5
```

```text
running
  dbus.service              loaded active running D-Bus System Message Bus
  getty@tty1.service        loaded active running Getty on tty1
  ldconfig.service          loaded active exited  Rebuild Dynamic Linker Cache
  systemd-journal-catalog-update.service loaded active exited Rebuild Journal Catalog
  systemd-journal-flush.service          loaded active exited Flush Journal to Persistent Storage
```

Line by line: `running` means every unit that should be active is active. Each row shows the unit, its load state, its active state, its sub-state and a description. Note `active exited`: a oneshot unit that ran and finished successfully is still "active" because it is marked as remaining.

### PID 1 identity

```bash
ps -p 1 -o pid,comm,args
```

```text
    PID COMMAND         COMMAND
      1 systemd         /sbin/init
```

Line by line: PID 1 is `/sbin/init`, which is a symlink to systemd on modern distributions.

## Files and configuration

| Path | Purpose |
|---|---|
| `/usr/lib/systemd/system/` | Distribution units |
| `/etc/systemd/system/` | Administrator units, override distribution ones |
| `systemctl cat <unit>` | All files that make up a unit |
| `systemctl show <unit>` | Effective properties |
| `systemctl daemon-reload` | Reload unit files after a change |

## Guided walkthrough

1. Check overall health.

   ```bash
   systemctl is-system-running; systemctl --failed --no-pager
   ```

2. List failed units, if any, and inspect one.

   ```bash
   systemctl --failed --no-pager | head -5
   ```

3. Show where a unit's configuration comes from.

   ```bash
   systemctl cat systemd-journald.service | head -6
   ```

4. Show the boot timing systemd recorded.

   ```bash
   systemd-analyze | head -2
   ```

## Common mistakes

### Service edits have no effect

Cause: unit file changed but systemd has not reloaded it.

Fix: `systemctl daemon-reload`, then restart the unit.

### `degraded` ignored

Cause: it looks like a warning.

Fix: `systemctl --failed` names the unit; investigate before it becomes an outage.

### Killing PID 1 to restart services

Cause: it looks like the parent of everything.

Fix: never; the kernel panics. Restart individual units.

## Security notes

- Unit files in `/etc/systemd/system` can override distribution units; an attacker with root can persist there, so audit overrides.
- A service with `Restart=always` and a failing binary becomes a restart loop that masks the real fault.
- `systemctl edit` creates drop-in files, which are easier to audit than edited copies.
- Journal access is a log-integrity question; see lesson 06.13.

## Who uses this

- System administrators: daily service management.
- DevOps engineers: units shipped in containers and images.
- Network engineers: appliance service management.
- Security practitioners: persistence in unit files.
- Support staff: "is it running" has an exact answer here.

## Debian and RHEL differences

| Item | Debian family | RHEL family |
|---|---|---|
| PID 1 | systemd | systemd |
| Unit dir | `/usr/lib/systemd/system` | `/usr/lib/systemd/system` |
| Admin overrides | `/etc/systemd/system` | `/etc/systemd/system` |
| `systemd-analyze` | available | available |

## Exercises

**Beginner.** Report the system state and list the first five service units.

**Intermediate.** Find a unit with `active exited` and explain why that is not a failure.

**Challenge.** Explain what differs between `systemctl restart` and killing the main process of a service with `Restart=always`, and which you would use in an incident.

## Knowledge check

1. What is PID 1 on a modern Linux system?
2. What does `degraded` mean?
3. What does `active exited` mean?
4. What must happen after editing a unit file?
5. Why must you never kill PID 1?

## Summary and further reading

systemd is PID 1: service manager, cgroup manager and reaper. Its state names and unit model explain most operational commands in the rest of this module.

- `man 1 systemctl`, `man 1 systemd`, `man 5 systemd.unit`
- `man 1 systemd-analyze`

## Navigation

Previous: [The kernel and initramfs](03-kernel-and-initramfs.md)
Next: [Processes, threads and states](05-processes-threads-and-states.md)
Module: [Module 06 overview](README.md)
