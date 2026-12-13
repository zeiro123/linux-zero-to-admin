---
title: journalctl
module: 06
lesson: 13
difficulty: intermediate
time: 30 minutes
prerequisites: [06-12]
---

# journalctl

| | |
|---|---|
| Difficulty | Intermediate |
| Estimated time | 30 minutes |
| Prerequisites | Lesson 06.12 |

## What you will be able to do

- Filter the journal by unit, time, priority and boot.
- Explain why the journal is not a plain text file and where it can be lost.
- Make the journal persistent and cap its size.
- Find the first error around a failure instead of reading the whole log.

## Why it matters

A failing service usually explains itself once, at the moment it fails. Being able to ask "show me this unit's errors from the last boot, with context" is the difference between a five-minute diagnosis and an hour of scrolling.

The default journal is in memory: on many systems it disappears at reboot unless configured otherwise.

## In plain language

journald collects output from the kernel, services and the system, in a structured binary format. `journalctl` reads it.

Because entries are structured, you filter by fields, not by grepping text.

## Technically

journald stores entries as records with fields: `_SYSTEMD_UNIT`, `_PID`, `PRIORITY`, `_COMM`, `_BOOT_ID`, `MESSAGE`, plus custom fields sent by applications.

Storage is controlled by `Storage=` in `/etc/systemd/journald.conf`: `volatile` (memory, default on some distributions), `persistent` (`/var/log/journal`), `auto` (persistent if the directory exists), `none`.

Priorities run 0 (emerg) to 7 (debug), same as syslog. `-p err` means "err and more severe".

## Diagram

```mermaid
flowchart LR
    K[kernel] --> J[journald]
    S[services stdout and stderr] --> J
    Y[syslog socket] --> J
    J --> M[memory or /var/log/journal]
    M --> C[journalctl filters]
```

One collector, several sources, filtered on read.

## Commands

### Unit history

```bash
journalctl -u demo --no-pager -n 4
```

```text
Dec 13 17:10:15 f87a14bb3051 systemd[1]: Starting demo.service - Demo oneshot service...
Dec 13 17:10:15 f87a14bb3051 systemd[1]: Finished demo.service - Demo oneshot service.
```

Line by line: two entries, from the same boot, tagged with the unit. `Starting` and `Finished` with no error lines between them is what a healthy oneshot looks like.

### The filters that matter

```bash
journalctl -u ssh -p err -b --no-pager | tail -5
journalctl --since '10 min ago' --no-pager | tail -5
journalctl -b -1 -p err --no-pager | head -5
```

Line by line: the first shows errors from this unit in this boot; the second shows recent entries regardless of unit; the third shows errors from the previous boot, which is how you investigate a crash after reboot.

## Files and configuration

| Path or setting | Purpose |
|---|---|
| `/var/log/journal/` | Persistent storage |
| `/etc/systemd/journald.conf` | `Storage=`, `SystemMaxUse=` |
| `journalctl -b` | This boot |
| `journalctl -b -1` | Previous boot |
| `journalctl --list-boots` | Boot index |
| `journalctl -f` | Follow |
| `journalctl -o json-pretty` | Structured view |

## Guided walkthrough

1. Check whether the journal survives reboot.

   ```bash
   ls -d /var/log/journal 2>/dev/null && echo persistent || echo "volatile: lost on reboot"
   grep -E '^#?Storage=' /etc/systemd/journald.conf
   ```

2. Make it persistent in a lab VM and cap it.

   ```bash
   sudo mkdir -p /var/log/journal
   sudo sed -i 's/^#Storage=.*/Storage=persistent/' /etc/systemd/journald.conf
   sudo sed -i 's/^#SystemMaxUse=.*/SystemMaxUse=500M/' /etc/systemd/journald.conf
   sudo systemctl restart systemd-journald
   ```

3. List boots and read the previous one.

   ```bash
   journalctl --list-boots --no-pager | tail -3
   ```

4. Follow a unit live while you break it.

   ```bash
   journalctl -u ticker -f
   ```

## Common mistakes

### "No entries" for a unit that clearly failed

Cause: journal is volatile and the machine rebooted; or the service logs elsewhere.

Fix: enable persistence; check `StandardOutput=` in the unit; check the application's own log file.

### Journal grows without limit

Cause: no `SystemMaxUse`.

Fix: set `SystemMaxUse=` and `SystemKeepFree=`; journald also enforces a default cap but a busy host reaches it.

### `journalctl -u service` empty but syslog has lines

Cause: the unit name is wrong, or the messages came from a child not in the unit's cgroup.

Fix: check `systemctl status` for the exact unit name; search by `_PID` or `_COMM`.

### Missing messages after a crash

Cause: journald had not flushed to disk.

Fix: persistence plus `SyncIntervalSec=`; accept that a hard crash loses the last moments.

## Security notes

- Journal files are readable only by root and the `systemd-journal` group; membership is effectively read access to all logs.
- Logs can contain secrets; do not log credentials, and review what applications print.
- `journalctl --vacuum-time=1d` deletes history, which also deletes evidence; treat it as a destructive action.
- Remote forwarding (`journal-upload` or rsyslog) is how logs survive a compromised host.

## Who uses this

- System administrators: first stop for anything that failed.
- DevOps engineers: container and unit logs in one place.
- Network engineers: appliance logs where journald exists.
- Security practitioners: timeline reconstruction across boots.
- Support staff: "show me the error" is this lesson.

## Debian and RHEL differences

| Item | Debian family | RHEL family |
|---|---|---|
| Default storage | persistent on server installs | persistent |
| Config | `/etc/systemd/journald.conf` | same |
| rsyslog alongside | often installed | installed |

## Exercises

**Beginner.** Show the last five entries for one unit and identify the boot they belong to.

**Intermediate.** Show all errors from the previous boot and explain why the previous boot matters.

**Challenge.** A service fails once at 03:00 and works when restarted manually. Write the commands you would use to find the cause, and explain which journal settings would have made that impossible.

## Knowledge check

1. Where does journald store entries by default?
2. What does `-p err` filter?
3. What does `-b -1` select?
4. Why is the journal structured rather than plain text?
5. What setting makes it persistent?

## Summary and further reading

The journal is structured, filtered at read time, and volatile unless configured. Filter by unit, priority, time and boot, and make it persistent before you need it.

- `man 1 journalctl`, `man 5 journald.conf`, `man 7 systemd.journal-fields`

## Navigation

Previous: [systemd timers](12-systemd-timers.md)
Next: [rsyslog and logrotate](14-rsyslog-and-logrotate.md)
Module: [Module 06 overview](README.md)
