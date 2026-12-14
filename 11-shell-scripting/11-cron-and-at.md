---
title: cron and at
module: 11
lesson: 11
difficulty: intermediate
time: 30 minutes
prerequisites: [11-10]
---

# cron and at

| | |
|---|---|
| Difficulty | Intermediate |
| Estimated time | 30 minutes |
| Prerequisites | Lesson 11.10 |

## What you will be able to do

- Write correct crontab entries and explain every field.
- Predict the environment a cron job runs in, and what breaks because of it.
- Prevent overlapping runs with a lock.
- Choose between cron and `at` for one-off work.

## Why it matters

Cron jobs fail in production for four reasons almost every time: a PATH that does not include the tool, a relative path, no shell login environment, and a previous run still holding a lock. All four are predictable.

## In plain language

Cron runs commands on a schedule, with almost no environment. `at` runs a command once, later.

## Technically

Five fields: minute, hour, day of month, month, day of week. `*` is every, `*/5` every five, `1-5` a range, `1,15` a list, `@daily` a shortcut.

`crontab -e` edits the user's table; `/etc/cron.d/` holds system files with an extra user field. Output is mailed to the owner (or `MAILTO`); with no MTA, output is lost, which is why jobs "silently fail".

## Diagram

```mermaid
flowchart LR
    T["5 4 * * *"] --> M[minute 5 hour 4]
    M --> R[run as the job owner]
    R --> E[minimal environment]
    E --> L[log to a file yourself]
```

The schedule is the easy part; the environment is what fails.

## Commands

### The environment difference

```bash
env -i /bin/sh -c 'echo "PATH=$PATH"; command -v jq || echo "jq not found"'
```

Line by line: `env -i` approximates cron's environment, which is close to empty. Running your job under it reveals the PATH problem before production does, which is the whole trick.

### A job that logs and locks

```bash
#!/bin/bash
set -euo pipefail
exec 9>/tmp/cron-lock.lock
if ! flock -n 9; then
  printf 'previous run still active; exiting\n'
  exit 0
fi
printf 'acquired lock, working\n'
sleep 1
printf 'work finished\n'
```

```text
acquired lock, working
work finished
```

Line by line: `exec 9>` opens a long-lived file descriptor, and `flock -n 9` takes an exclusive lock without waiting. If the previous run still holds it, the new run exits 0 immediately rather than stacking up. This is the standard answer to overlapping runs.

## Files and configuration

| Path | Purpose |
|---|---|
| `crontab -e`, `crontab -l` | User table |
| `/etc/crontab` | System table with user field |
| `/etc/cron.d/*` | Drop-in system jobs |
| `/var/spool/cron/crontabs/` | Stored user tables, Debian |
| `/var/log/cron`, `journalctl -u cron` | Job execution log |

## Guided walkthrough

1. Write a job with an explicit PATH and absolute paths.

   ```bash
   crontab -l 2>/dev/null; (crontab -l 2>/dev/null; echo '5 4 * * * PATH=/usr/local/bin:/usr/bin:/bin /usr/local/bin/backup.sh >> /var/log/backup.log 2>&1') | crontab -
   crontab -l
   ```

2. Test the job the way cron would run it.

   ```bash
   env -i PATH=/usr/local/bin:/usr/bin:/bin /bin/bash -c '/usr/local/bin/backup.sh'
   ```

3. Add a lock so the job cannot overlap.

   ```bash
   flock -n /tmp/backup.lock /usr/local/bin/backup.sh
   ```

4. Schedule a one-off job with `at`.

   ```bash
   echo '/usr/local/bin/backup.sh' | at now + 10 minutes 2>/dev/null || echo "at not installed here"
   ```

## Common mistakes

### Job works by hand, fails in cron

Cause: the interactive shell has a PATH and aliases that cron does not.

Fix: set `PATH=` in the crontab, use absolute paths, and test with `env -i`.

### Output disappears

Cause: no MTA, so mail is dropped.

Fix: redirect explicitly to a log file, and monitor that file.

### Overlapping runs

Cause: the job takes longer than the interval.

Fix: `flock -n`, and exit quietly if a run is already active.

### `%` in the command

Cause: cron treats `%` as a newline.

Fix: escape as `\%`, or move the logic into a script.

## Security notes

- Crontabs are per-user; a compromised account with cron access can persist indefinitely.
- `PATH` inside a crontab is an execution path: do not include world-writable directories.
- Jobs run as their owner with full privileges; a writable script is a privilege escalation.
- Redirect logs to a location with restrictive permissions if the job handles sensitive data.

## Who uses this

- System administrators: routine maintenance.
- DevOps engineers: prefer timers, but cron remains everywhere.
- Network engineers: device and host polling.
- Security practitioners: persistence mechanisms and audit.
- Support staff: "the nightly job did not run".

## Debian and RHEL differences

| Item | Debian family | RHEL family |
|---|---|---|
| Service | `cron` | `crond` |
| Log | `/var/log/syslog` | `/var/log/cron` |
| Spool | `/var/spool/cron/crontabs` | `/var/spool/cron` |

## Exercises

**Beginner.** Write a crontab entry that runs a script every five minutes and logs its output.

**Intermediate.** Show why a job that works interactively fails with `env -i`, and fix it.

**Challenge.** Design a nightly backup schedule at 02:30 that must never overlap and must alert when it fails, using cron plus a wrapper script.

## Knowledge check

1. What are the five time fields?
2. What is cron's environment like?
3. Why does output vanish?
4. What does `flock -n` prevent?
5. How do you test a job as cron would run it?

## Summary and further reading

Cron is a scheduler with no environment: set PATH, use absolute paths, redirect output, and lock against overlap. Test with `env -i` before deploying.

- `man 5 crontab`, `man 1 crontab`, `man 1 at`
- `man 1 flock`

## Navigation

Previous: [Debugging and ShellCheck](10-debugging-and-shellcheck.md)
Next: [systemd timers for scripts](12-systemd-timers-for-scripts.md)
Module: [Module 11 overview](README.md)
