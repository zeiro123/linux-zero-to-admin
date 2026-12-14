---
title: systemd timers for scripts
module: 11
lesson: 12
difficulty: intermediate
time: 25 minutes
prerequisites: [11-11]
---

# systemd timers for scripts

| | |
|---|---|
| Difficulty | Intermediate |
| Estimated time | 25 minutes |
| Prerequisites | Lesson 11.11 |

## What you will be able to do

- Pair a timer with a service unit for a script.
- Choose the right scheduling directive for the job.
- Verify a timer is armed without waiting for it to fire.
- Migrate a cron job to a timer and say what improves.

## Why it matters

Timers give you logging in the journal, dependency ordering, resource limits, catch-up after downtime and no overlapping runs by construction. They are the modern default for scheduled work on systemd hosts.

## In plain language

A timer is a schedule; a service is the script. Name them the same and the timer activates the service.

## Technically

| Directive | Use |
|---|---|
| `OnCalendar=` | Wall clock, for business-hours work |
| `OnBootSec=` | Relative to boot |
| `OnUnitActiveSec=` | Relative to the last run |
| `Persistent=true` | Run once after downtime if a run was missed |
| `RandomizedDelaySec=` | Spread load across hosts |
| `AccuracySec=` | Coalescing window |

A `Type=oneshot` service is the normal partner: it runs, exits, and its result is recorded.

## Diagram

```mermaid
flowchart LR
    T["backup.timer"] -->|activates| S["backup.service"]
    S --> J[journal entry per run]
    P[Persistent=true] --> C[catch-up after downtime]
```

Two units, one job, logged and supervised.

## Commands

### The pair, as verified in module 06

```bash
systemctl list-timers demo.timer --no-pager
```

```text
NEXT                        LEFT LAST PASSED UNIT       ACTIVATES
Sun 2026-12-13 17:11:00 UTC  43s -         - demo.timer demo.service
```

Line by line: `NEXT` and `LEFT` prove the schedule parsed and is armed; `ACTIVATES` names the paired service. If `LEFT` shows nothing, the timer is not started.

```bash
systemctl status demo --no-pager | head -6
```

```text
● demo.service - Demo oneshot service
     Loaded: loaded (/etc/systemd/system/demo.service; disabled; preset: enabled)
     Active: active (exited) since Sun 2026-12-13 17:10:15 UTC; 10ms ago
    Process: 435 ExecStart=/bin/sh -c 'date -Iseconds > /run/demo.stamp' (code=exited, status=0/SUCCESS)
```

Line by line: `active (exited)` with a successful `Process:` status is what a healthy oneshot looks like. A failed run shows `failed` and the exit status here, with the output in the journal.

## Files and configuration

| Path | Purpose |
|---|---|
| `/etc/systemd/system/name.timer` | Schedule |
| `/etc/systemd/system/name.service` | Script |
| `systemctl list-timers` | All armed timers |
| `systemd-analyze calendar '...'` | Validate an expression |
| `journalctl -u name` | Run history |

## Guided walkthrough

1. Validate a calendar expression before writing it.

   ```bash
   systemd-analyze calendar 'Mon..Fri 02:30' | head -4
   ```

2. Create the service and timer pair.

   ```bash
   sudo tee /etc/systemd/system/backup.service >/dev/null <<'EOF'
   [Service]
   Type=oneshot
   ExecStart=/usr/local/bin/backup.sh
   User=root
   EOF
   sudo tee /etc/systemd/system/backup.timer >/dev/null <<'EOF'
   [Timer]
   OnCalendar=*-*-* 02:30:00
   Persistent=true
   RandomizedDelaySec=300
   [Install]
   WantedBy=timers.target
   EOF
   sudo systemctl daemon-reload && sudo systemctl enable --now backup.timer
   ```

3. Confirm it is armed.

   ```bash
   systemctl list-timers backup.timer --no-pager
   ```

4. Run it once now without waiting.

   ```bash
   sudo systemctl start backup.service; journalctl -u backup -n 5 --no-pager
   ```

## Common mistakes

### Timer enabled but never fires

Cause: the paired service is missing, or the timer was enabled but not started.

Fix: `enable --now`, and check `list-timers`.

### Runs stacking up

Cause: the service is `Type=simple` and forks, so systemd thinks it finished.

Fix: `Type=oneshot` for scripts, which blocks until the process exits.

### Missed runs after downtime

Cause: `Persistent` was not set.

Fix: `Persistent=true` for jobs that must catch up; leave it off for jobs like log rotation where a burst is worse than a skip.

### Script cannot find its tools

Cause: systemd's PATH is minimal too.

Fix: absolute paths in the script, or `Environment=` in the unit.

## Security notes

- Timer services run as the unit's `User=`, so a timer does not need root unless the script does.
- `Persistent=true` after a long outage can run many catch-up jobs; pair with `RandomizedDelaySec`.
- A writable script plus a root timer is a persistence path; keep both root-owned.
- Timer runs are in the journal, which makes them auditable in a way cron jobs often are not.

## Who uses this

- System administrators: replacing cron.
- DevOps engineers: jobs shipped with the application.
- Network engineers: scheduled collection.
- Security practitioners: auditing scheduled persistence.
- Support staff: "did the job run" answered by the journal.

## Debian and RHEL differences

| Item | Debian family | RHEL family |
|---|---|---|
| Timer dir | `/etc/systemd/system` | `/etc/systemd/system` |
| `systemd-analyze calendar` | available | available |
| Cron alongside | installed | installed |

## Exercises

**Beginner.** Write a timer that runs a script hourly and prove it is armed.

**Intermediate.** Add persistence and jitter, then explain what each changes.

**Challenge.** Migrate an existing crontab entry to a timer, then compare what each gives you for logging, overlap, catch-up and environment.

## Knowledge check

1. What activates a service from a timer?
2. What does `Persistent=true` do?
3. Why use `Type=oneshot`?
4. How do you check a timer is armed?
5. What does `RandomizedDelaySec` prevent?

## Summary and further reading

Timers schedule and services execute, with logs and supervision for free. Validate the expression, confirm with `list-timers`, and choose persistence deliberately.

- `man 5 systemd.timer`, `man 7 systemd.time`
- `man 1 systemctl`

## Navigation

Previous: [cron and at](11-cron-and-at.md)
Next: [Python for administrators](13-python-for-administrators.md)
Module: [Module 11 overview](README.md)
