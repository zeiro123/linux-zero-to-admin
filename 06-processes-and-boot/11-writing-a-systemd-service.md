---
title: Writing a systemd service
module: 06
lesson: 11
difficulty: intermediate
time: 35 minutes
prerequisites: [06-10]
---

# Writing a systemd service

| | |
|---|---|
| Difficulty | Intermediate |
| Estimated time | 35 minutes |
| Prerequisites | Lesson 06.10 |

## What you will be able to do

- Write a correct unit file from scratch.
- Choose between `simple`, `oneshot`, `forking` and `notify` service types.
- Validate a unit before starting it.
- Harden a service with the settings that cost nothing to add.

## Why it matters

Every daemon on a modern system is a unit, and every custom script that must run reliably should be one too. A unit gives you restart policy, logging, resource limits and dependency ordering that a background process never has.

A wrong `Type=` is the most common reason a service looks "started" and does nothing.

## In plain language

A unit file is a description: what to run, as which user, from which directory, what to do if it exits, and what it needs.

systemd reads it, starts it, watches it, and logs everything it says.

## Technically

Three sections: `[Unit]` for metadata and dependencies, `[Service]` for process behaviour, `[Install]` for what `enable` does.

| Type | Use when |
|---|---|
| `simple` | The process stays in the foreground (default) |
| `exec` | Like simple, but started only after `execve` succeeds |
| `oneshot` | The process runs and exits; use with `RemainAfterExit=` |
| `forking` | The process backgrounds itself, common for legacy daemons |
| `notify` | The process signals readiness with `sd_notify` |
| `idle` | Delayed until other jobs finish |

Key settings: `ExecStart` (required, absolute path), `User`, `Group`, `WorkingDirectory`, `Restart`, `RestartSec`, `EnvironmentFile`, `StandardOutput`, `TimeoutStopSec`.

## Diagram

```mermaid
flowchart LR
    U["[Unit]"] --> S["[Service]"]
    S --> I["[Install]"]
    I --> E[enable creates wants symlink]
    S --> R[systemd supervises and restarts]
```

Metadata, behaviour, and how it is enabled.

## Commands

### A complete oneshot unit

```bash
cat >/etc/systemd/system/demo.service <<'EOF'
[Unit]
Description=Demo oneshot service
After=network.target

[Service]
Type=oneshot
ExecStart=/bin/sh -c 'date -Iseconds > /run/demo.stamp'
RemainAfterExit=yes
User=root

[Install]
WantedBy=multi-user.target
EOF
systemd-analyze verify /etc/systemd/system/demo.service && echo "verify ok"
```

```text
verify ok
```

Line by line: the heredoc writes the unit; `verify` parses it and reports unknown directives or bad executables before you try to start it. It is the cheapest test available and routinely skipped.

### Start, inspect, enable

```bash
systemctl daemon-reload
systemctl start demo
systemctl status demo --no-pager | head -8
cat /run/demo.stamp
```

```text
● demo.service - Demo oneshot service
     Loaded: loaded (/etc/systemd/system/demo.service; disabled; preset: enabled)
     Active: active (exited) since Sun 2026-12-13 17:10:15 UTC; 10ms ago
 Invocation: 32ca99ae5aa44b8f8797e03a697e1714
    Process: 435 ExecStart=/bin/sh -c date -Iseconds > /run/demo.stamp (code=exited, status=0/SUCCESS)
   Main PID: 435 (code=exited, status=0/SUCCESS)
   Mem peak: 2.2M
        CPU: 14ms
2026-12-13T17:10:15+00:00
```

Line by line: `active (exited)` with `RemainAfterExit=yes` means the job completed and the unit stays active as a marker. The `Process:` line gives the exit status, `Mem peak` and `CPU` are systemd's own accounting, and the stamp file proves the command actually ran.

```bash
systemctl enable demo
```

```text
Created symlink '/etc/systemd/system/multi-user.target.wants/demo.service' → '/etc/systemd/system/demo.service'.
```

Line by line: `enable` does not start anything; it creates the symlink that makes the unit part of `multi-user.target` at boot. `WantedBy=` is what determines that path.

## Files and configuration

| Setting | Purpose |
|---|---|
| `ExecStart` | Absolute path, arguments allowed |
| `Restart=on-failure` | Restart when it exits non-zero |
| `RestartSec=5` | Delay between restarts |
| `User=`, `Group=` | Drop privileges |
| `EnvironmentFile=-/etc/sysconfig/x` | Optional env file |
| `StandardOutput=journal` | Default; captured by journald |
| `NoNewPrivileges=yes` | Blocks SUID escalation from the service |
| `ProtectSystem=strict` | Read-only `/usr`, `/boot`, `/etc` |

## Guided walkthrough

1. Write a long-running service with a restart policy.

   ```bash
   sudo tee /etc/systemd/system/ticker.service >/dev/null <<'EOF'
   [Unit]
   Description=Ticker

   [Service]
   ExecStart=/bin/sh -c 'while :; do echo tick; sleep 5; done'
   Restart=on-failure
   RestartSec=2

   [Install]
   WantedBy=multi-user.target
   EOF
   sudo systemd-analyze verify /etc/systemd/system/ticker.service
   ```

2. Start it and watch the journal.

   ```bash
   sudo systemctl daemon-reload && sudo systemctl start ticker
   journalctl -u ticker -n 3 --no-pager
   ```

3. Break it deliberately and confirm the restart behaviour.

   ```bash
   sudo systemctl kill -s KILL ticker; sleep 3; systemctl is-active ticker
   ```

4. Inspect the effective configuration.

   ```bash
   systemctl show ticker -p Restart -p RestartSec -p User
   ```

## Common mistakes

### Service starts and immediately becomes inactive

Cause: `Type=simple` with a command that exits at once.

Fix: `Type=oneshot` with `RemainAfterExit=yes` for jobs, or keep the process in the foreground for daemons.

### `status=203/EXEC`

Cause: the executable in `ExecStart` does not exist, is not executable, or is not an absolute path.

Fix: check the path and the shebang; run `systemd-analyze verify`.

### Works by hand, fails under systemd

Cause: different environment, working directory or user.

Fix: set `WorkingDirectory=`, `EnvironmentFile=`, and test as the service user.

### Changes ignored

Cause: no `daemon-reload`.

Fix: reload after every unit edit, then restart the unit.

## Security notes

- `User=` plus `NoNewPrivileges=yes` plus `ProtectSystem=strict` is a baseline that costs nothing.
- `ProtectHome=yes`, `PrivateTmp=yes` and `RestrictAddressFamilies=` narrow the attack surface further.
- A unit running as root with `ExecStart` in a writable directory is a privilege escalation path.
- Read `systemd-analyze security <unit>` for a scored assessment of what is missing.

## Who uses this

- System administrators: wrapping scripts and daemons properly.
- DevOps engineers: the same unit in every image.
- Network engineers: device-side service definitions.
- Security practitioners: hardening scores and unit audits.
- Support staff: "it works when I run it" is this lesson.

## Debian and RHEL differences

| Item | Debian family | RHEL family |
|---|---|---|
| Unit dir | `/etc/systemd/system` | `/etc/systemd/system` |
| Env files | `/etc/default/*` | `/etc/sysconfig/*` |
| `systemd-analyze security` | available | available |

## Exercises

**Beginner.** Write a oneshot unit that writes the date to a file and prove it ran.

**Intermediate.** Write a long-running unit with `Restart=on-failure`, kill it, and show the restart in the journal.

**Challenge.** Write a unit for an application that must run as a dedicated user, read a secret from an environment file, and be unable to write anywhere except `/var/lib/app`. List the directives and justify each.

## Knowledge check

1. What are the three sections of a unit file?
2. When is `Type=oneshot` correct?
3. What does `systemd-analyze verify` check?
4. What does `enable` actually do?
5. What does `status=203/EXEC` mean?

## Summary and further reading

A unit describes what to run, how to supervise it and when to enable it. Write it, verify it, reload, start, then read `status` and the journal. Harden it with the directives that cost nothing.

- `man 5 systemd.service`, `man 5 systemd.exec`, `man 1 systemd-analyze`
- `man 5 systemd.unit`

## Navigation

Previous: [Units and targets](10-units-and-targets.md)
Next: [systemd timers](12-systemd-timers.md)
Module: [Module 06 overview](README.md)
