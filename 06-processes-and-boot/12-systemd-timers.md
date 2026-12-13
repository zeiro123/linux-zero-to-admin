---
title: systemd timers
module: 06
lesson: 12
difficulty: intermediate
time: 25 minutes
prerequisites: [06-11]
---

# systemd timers

| | |
|---|---|
| Difficulty | Intermediate |
| Estimated time | 25 minutes |
| Prerequisites | Lesson 06.11 |

## What you will be able to do

- Write a timer and the service it activates.
- Choose between `OnCalendar=`, `OnBootSec=` and `OnUnitActiveSec=`.
- Test a calendar expression before trusting it.
- State when a timer is better than cron, and when it is not.

## Why it matters

Timers give you what cron lacks: logging in the journal, missed-run catch-up with `Persistent=`, dependency ordering, resource control and randomisation.

They are the modern default for scheduled work on systemd hosts, and the unit pairing is the only thing that confuses people.

## In plain language

A timer is a schedule. It does not run commands; it activates a service of the same name.

Write `backup.timer` and `backup.service`, enable the timer, and the service runs on schedule.

## Technically

| Setting | Meaning |
|---|---|
| `OnCalendar=` | Wall-clock schedule, systemd calendar syntax |
| `OnBootSec=` | Relative to boot |
| `OnUnitActiveSec=` | Relative to the last activation |
| `Persistent=true` | Run a missed job after downtime |
| `AccuracySec=` | Coalescing window, default 1 minute |
| `RandomizedDelaySec=` | Jitter, spreads load |

Calendar syntax: `*-*-* 02:30:00` is daily at 02:30; `Mon..Fri *-*-* 09:00` is weekdays at 09:00; `*:0/15` is every 15 minutes. `systemd-analyze calendar` validates an expression and prints the next elapse.

## Diagram

```mermaid
flowchart LR
    T["demo.timer OnCalendar"] --> A[activates]
    A --> S["demo.service oneshot"]
    S --> L[journal records the run]
    P[Persistent=true] --> M[Missed run after downtime]
```

The timer schedules; the service does the work.

## Commands

### A timer, doing its job

```bash
cat >/etc/systemd/system/demo.timer <<'EOF'
[Unit]
Description=Run demo every minute

[Timer]
OnCalendar=*:0/1
Persistent=true

[Install]
WantedBy=timers.target
EOF
systemctl daemon-reload
systemctl start demo.timer
systemctl list-timers demo.timer --no-pager | head -3
```

```text
NEXT                        LEFT LAST PASSED UNIT       ACTIVATES
Sun 2026-12-13 17:11:00 UTC  43s -         - demo.timer demo.service
```

Line by line: `list-timers` shows the next elapse, how long until it, when it last ran, the timer and the unit it activates. `LEFT 43s` proves the schedule parsed and is armed.

### Checking an expression

```bash
systemd-analyze calendar '*:0/15' | head -5
systemd-analyze calendar 'Mon..Fri *-*-* 09:00:00'
```

Line by line: prints the normalised form, the next elapse and the time until it. Do this before deploying; a malformed calendar expression is otherwise silent until the job never runs.

## Files and configuration

| Setting | Example |
|---|---|
| Daily at 02:30 | `OnCalendar=*-*-* 02:30:00` |
| Every 15 minutes | `OnCalendar=*:0/15` |
| Weekdays at 09:00 | `OnCalendar=Mon..Fri 09:00` |
| Hourly | `OnCalendar=hourly` (shorthand) |
| After boot and hourly | `OnBootSec=5min`, `OnUnitActiveSec=1h` |

## Guided walkthrough

1. Create the pair with a visible effect.

   ```bash
   sudo tee /etc/systemd/system/stamp.service >/dev/null <<'EOF'
   [Service]
   Type=oneshot
   ExecStart=/bin/sh -c 'date -Iseconds >> /var/log/stamp.log'
   EOF
   sudo tee /etc/systemd/system/stamp.timer >/dev/null <<'EOF'
   [Timer]
   OnCalendar=*:0/2
   Persistent=true
   [Install]
   WantedBy=timers.target
   EOF
   sudo systemctl daemon-reload && sudo systemctl enable --now stamp.timer
   ```

2. Wait and confirm it ran.

   ```bash
   systemctl list-timers stamp.timer --no-pager | head -2
   sudo tail -2 /var/log/stamp.log
   ```

3. Run it immediately without changing the schedule.

   ```bash
   sudo systemctl start stamp.service; journalctl -u stamp -n 3 --no-pager
   ```

4. Prove persistence semantics by stopping the machine before a scheduled time and checking after boot.

## Common mistakes

### Timer enabled, service never runs

Cause: the service is missing, or is not oneshot and exits immediately, or the timer is not started (`enable` without `--now`).

Fix: check both units, `systemctl list-timers`, and the journal for the service.

### Schedule never fires

Cause: invalid calendar expression.

Fix: `systemd-analyze calendar '<expr>'` and use the normalised form it prints.

### Duplicate runs on a cluster

Cause: timers are per machine; nothing coordinates them.

Fix: use `RandomizedDelaySec=` and a lock, or move to a scheduler designed for clusters.

### Long jobs overlap

Cause: the timer fires again while the previous run is still active.

Fix: timers do not overlap a running service of the same name, but a `Type=simple` service that forked will look finished; use `Type=oneshot` and let it block.

## Security notes

- Timer-activated services run as the unit's `User=`, not as whoever enabled the timer.
- `Persistent=true` can cause a burst of catch-up jobs after downtime; consider `AccuracySec=` and jitter.
- A writable service unit plus a timer is a persistence mechanism; audit both.
- Journal entries for timer runs are the audit trail; do not disable them.

## Who uses this

- System administrators: replacing cron with logged, supervised jobs.
- DevOps engineers: periodic jobs shipped in images.
- Network engineers: scheduled configuration collection.
- Security practitioners: auditing persistence and scheduled tasks.
- Support staff: "the nightly job did not run" starts with `list-timers`.

## Debian and RHEL differences

| Item | Debian family | RHEL family |
|---|---|---|
| `cron` still present | yes | yes |
| systemd timers | available | available |
| Timer logs | journald | journald |

## Exercises

**Beginner.** Write a timer that runs a service every minute and prove it with `list-timers`.

**Intermediate.** Write a weekly timer and validate the expression with `systemd-analyze calendar`.

**Challenge.** A job must run nightly, catch up after downtime, and never overlap. Write both units and explain which directive provides each property.

## Knowledge check

1. What does a timer activate?
2. What does `Persistent=true` do?
3. How do you validate a calendar expression?
4. What is `AccuracySec` for?
5. When is cron still the better choice?

## Summary and further reading

Timers schedule, services work. `OnCalendar` for wall-clock, `OnBootSec` and `OnUnitActiveSec` for relative, `Persistent` for catch-up, `list-timers` to confirm.

- `man 5 systemd.timer`, `man 7 systemd.time`, `man 1 systemd-analyze`
- `man 5 systemd.service`

## Navigation

Previous: [Writing a systemd service](11-writing-a-systemd-service.md)
Next: [journalctl](13-journalctl.md)
Module: [Module 06 overview](README.md)
