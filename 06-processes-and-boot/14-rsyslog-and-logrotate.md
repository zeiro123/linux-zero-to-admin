---
title: rsyslog and logrotate
module: 06
lesson: 14
difficulty: intermediate
time: 25 minutes
prerequisites: [06-13]
---

# rsyslog and logrotate

| | |
|---|---|
| Difficulty | Intermediate |
| Estimated time | 25 minutes |
| Prerequisites | Lesson 06.13 |

## What you will be able to do

- Explain how journald and rsyslog coexist.
- Read the syslog priority and facility model.
- Write a logrotate rule and test it safely.
- Send logs to a central collector and say why that matters.

## Why it matters

The journal covers systemd-managed services, but many applications still write to `/var/log`, and almost every organisation forwards logs off the host. Without rotation, a chatty service fills the disk and the machine stops.

Both are routine administrative duties and both fail quietly until they matter.

## In plain language

rsyslog is the traditional log daemon: it receives messages and writes them to files by category. logrotate renames, compresses and deletes those files so they never grow without limit.

journald can feed rsyslog, so a modern host often runs both.

## Technically

A syslog message carries a facility (who: `auth`, `cron`, `daemon`, `kern`, `user`, `local0`-`local7`) and a severity (0 emerg to 7 debug). Rules in `/etc/rsyslog.conf` and `/etc/rsyslog.d/*.conf` select `facility.severity` and act on the match: write to a file, forward to a host, drop.

logrotate reads `/etc/logrotate.conf` and `/etc/logrotate.d/*`. For each file it can rotate on size or time, keep N copies, compress, and run a script after rotation.

## Diagram

```mermaid
flowchart LR
    A[applications] --> S[rsyslog]
    J[journald] --> S
    S --> F["/var/log/*.log"]
    F --> R[logrotate]
    R --> C[compressed archives]
    S --> H[central collector]
```

Write locally, rotate locally, forward centrally.

## Commands

### What is installed

```bash
command -v rsyslogd logrotate journalctl
ls /etc/logrotate.d | head -3
```

```text
/usr/bin/journalctl
alternatives
apt
dpkg
```

Line by line: in the minimal lab container only `journalctl` is present, so the syslog and logrotate binaries are absent; the configuration directory still exists because packages that ship rules create it. On a normal server you would see `/usr/sbin/rsyslogd` and `/usr/sbin/logrotate` at the top. This lesson therefore teaches the configuration from the distribution defaults rather than showing a live syslog capture, which this environment cannot provide.

### A logrotate rule

```text
/var/log/myapp/*.log {
    daily
    rotate 7
    compress
    delaycompress
    missingok
    notifempty
    create 0640 app app
    sharedscripts
    postrotate
        systemctl reload myapp >/dev/null 2>&1 || true
    endscript
}
```

Line by line: `daily` rotates once a day; `rotate 7` keeps seven archives; `compress` gzips them and `delaycompress` waits one cycle so the application can finish writing to the previous file; `create` recreates the file with an explicit mode and ownership, which is where most rotation bugs come from; `postrotate` tells the application to reopen its log.

### Testing without changing anything

```bash
logrotate -d /etc/logrotate.d/myapp
sudo logrotate -f /etc/logrotate.d/myapp
```

Line by line: `-d` is a dry run and prints every decision; `-f` forces a rotation now, which is how you test the whole rule including the scripts.

## Files and configuration

| Path | Purpose |
|---|---|
| `/etc/rsyslog.conf` | Main syslog configuration |
| `/etc/rsyslog.d/*.conf` | Drop-in rules |
| `/var/log/syslog` (Debian) | General log |
| `/var/log/messages` (RHEL) | General log |
| `/etc/logrotate.conf` | Defaults |
| `/etc/logrotate.d/*` | Per-application rules |
| `/var/lib/logrotate/status` | Last rotation times |

## Guided walkthrough

1. Check what your system uses.

   ```bash
   command -v rsyslogd logrotate; ls /etc/rsyslog.d 2>/dev/null | head -3
   ```

2. Find the rotation rule for an existing log.

   ```bash
   grep -l 'syslog\|messages' /etc/logrotate.d/* 2>/dev/null | head -3
   ```

3. Dry-run it and read the decisions.

   ```bash
   logrotate -d /etc/logrotate.conf 2>&1 | head -12
   ```

4. Confirm journald forwards to syslog on a host where both exist.

   ```bash
   grep -r 'ForwardToSyslog' /etc/systemd/journald.conf
   ```

## Common mistakes

### Application keeps writing to the rotated file

Cause: it opened the file descriptor before rotation and never reopened it.

Fix: `postrotate` with a reload or reopen signal, or `copytruncate` where reopening is impossible (with a risk of losing lines).

### Rotated files owned by root

Cause: `create` without an owner, and rotation runs as root.

Fix: `create 0640 app app`, and verify after a forced rotation.

### Disk still fills despite rotation

Cause: the log grows faster than the rotation interval, or rotation is failing silently.

Fix: rotate by `size`, check `/var/lib/logrotate/status`, and alert on free space.

### Duplicate lines in syslog and journal

Cause: both collect the same messages, which is normal when forwarding is on.

Fix: decide which is authoritative; do not disable one without knowing what reads it.

## Security notes

- Forwarding logs to another host is what makes them survive a compromise; local-only logs can be deleted by an attacker.
- Log files can contain personal data and secrets; retention is a policy decision, not just a disk decision.
- `chmod 640` on logs and a dedicated group limits who can read them.
- Logrotate scripts run as root: a writable rule file is a root execution path.

## Who uses this

- System administrators: disk space and log retention.
- DevOps engineers: application logs in containers and hosts.
- Network engineers: forwarding to a collector.
- Security practitioners: centralised, tamper-resistant logging.
- Support staff: "the disk is full again" is usually an unrotated log.

## Debian and RHEL differences

| Item | Debian family | RHEL family |
|---|---|---|
| General log | `/var/log/syslog` | `/var/log/messages` |
| rsyslog config dir | `/etc/rsyslog.d` | `/etc/rsyslog.d` |
| logrotate status | `/var/lib/logrotate/status` | `/var/lib/logrotate/logrotate.status` |
| Default rotate | weekly, 4 | weekly, 4 |

## Exercises

**Beginner.** Find which file holds the rotation rule for your general system log and state its retention.

**Intermediate.** Dry-run that rule and explain three decisions it prints.

**Challenge.** An application cannot reopen its log after rotation and cannot be restarted. Write the rule you would use, explain the trade-off, and state what you would monitor.

## Knowledge check

1. What does rsyslog do that journald does not?
2. What is a facility?
3. What does logrotate's `rotate 7` mean?
4. Why use `postrotate`?
5. Why forward logs to another host?

## Summary and further reading

journald collects, rsyslog routes to files and remote hosts, logrotate bounds the files. Rotation without a reopen step is the classic failure, and central forwarding is what makes logs evidence.

- `man 5 rsyslog.conf`, `man 8 logrotate`, `man 5 logrotate.conf`
- `man 5 journald.conf` for `ForwardToSyslog`

## Navigation

Previous: [journalctl](13-journalctl.md)
Next: [Module 07: Packages and software](../07-packages-and-software/README.md)
Module: [Module 06 overview](README.md)
