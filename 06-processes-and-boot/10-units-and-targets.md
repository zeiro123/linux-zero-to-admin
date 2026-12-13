---
title: Units and targets
module: 06
lesson: 10
difficulty: intermediate
time: 25 minutes
prerequisites: [06-09]
---

# Units and targets

| | |
|---|---|
| Difficulty | Intermediate |
| Estimated time | 25 minutes |
| Prerequisites | Lesson 06.09 |

## What you will be able to do

- Name the unit types and what each represents.
- Explain targets as groups of units and how they replace runlevels.
- Read a unit's dependencies and understand ordering versus requirement.
- Change the default boot target safely.

## Why it matters

systemd's model is units plus dependencies. Once you can read a unit file, you can answer "why did this start", "what does it need" and "what starts it" without trial and error.

Targets are how the system knows what "fully booted" means, and how you switch between a graphical and a text-only machine.

## In plain language

A unit is one thing systemd manages: a service, a socket, a timer, a mount, a device, a group of other units.

A target is a group. Booting to `multi-user.target` means "start everything in this group".

## Technically

| Type | Represents |
|---|---|
| `.service` | A process or set of processes |
| `.socket` | A listening socket, may activate a service |
| `.timer` | A schedule, may activate a service |
| `.mount` / `.automount` | A filesystem |
| `.device` | A device exposed by the kernel |
| `.target` | A group of units |
| `.path` | A file or directory watch |
| `.slice` | A cgroup for resource control |

Ordering and requirement are separate: `After=` orders, `Requires=` requires, `Wants=` prefers. A unit can be wanted without being ordered, and ordered without being required.

Common targets: `multi-user.target` (text, networking), `graphical.target` (display manager), `rescue.target` (single user, most services stopped), `emergency.target` (minimal shell).

## Diagram

```mermaid
flowchart TD
    G[graphical.target] --> M[multi-user.target]
    M --> B[basic.target]
    M --> N[network-online.target]
    M --> S[sshd.service]
    S --> So[sshd.socket]
```

Targets pull in units; units pull in what they need.

## Commands

### Listing

```bash
systemctl list-units --type=service --no-pager --no-legend | head -5
systemctl list-units --type=target --no-pager --no-legend | head -5
```

Line by line: the first lists active service units with state and description; the second lists targets. `--all` includes inactive units, which is how you find a unit that exists but is not running.

### Dependencies

```bash
systemctl list-dependencies multi-user.target --no-pager | head -8
systemctl show -p Requires -p After ssh 2>/dev/null
```

Line by line: the first prints the tree that makes up a target; the second shows two specific properties of one unit. Empty output means the unit is not present.

## Files and configuration

| Path | Purpose |
|---|---|
| `/usr/lib/systemd/system/` | Package-provided units |
| `/etc/systemd/system/` | Local units and overrides |
| `/etc/systemd/system/*.wants/` | Symlinks created by `enable` |
| `/etc/systemd/system/default.target` | Default target symlink |
| `systemctl get-default` | Read it |
| `systemctl set-default` | Change it |

## Guided walkthrough

1. Show the default target and the current one.

   ```bash
   systemctl get-default; systemctl is-active graphical.target multi-user.target
   ```

2. Inspect what a target requires.

   ```bash
   systemctl list-dependencies multi-user.target --no-pager | head -10
   ```

3. Read a unit's full definition, including drop-ins.

   ```bash
   systemctl cat systemd-journald.service | head -8
   ```

4. Show which units failed, if any.

   ```bash
   systemctl --failed --no-pager
   ```

5. Change the default target in a lab VM and confirm.

   ```bash
   sudo systemctl set-default multi-user.target; systemctl get-default
   ```

## Common mistakes

### Service starts before the network

Cause: `Requires=network.target` without ordering, or `network.target` instead of `network-online.target`.

Fix: add `After=network-online.target` and `Wants=network-online.target`.

### `enable` and `start` confused

Cause: both are needed for a service to run now and later.

Fix: `systemctl enable --now name`.

### Unit exists but is not listed

Cause: `list-units` shows active units by default.

Fix: `list-unit-files` or `list-units --all` to see everything.

### Graphical target on a server

Cause: the installer chose a desktop profile.

Fix: `set-default multi-user.target` and reboot, or `systemctl isolate multi-user.target` to test now.

## Security notes

- `Wants=` and `Requires=` can pull in units you did not intend; read the tree before blaming a service for starting.
- Drop-in files in `/etc/systemd/system/<unit>.d/` are a quiet persistence location; audit them.
- `systemctl mask` prevents a unit from being started at all, stronger than `disable`.
- Targets are a convenient way to disable whole capability sets, such as graphical login on a server.

## Who uses this

- System administrators: service layout and boot targets.
- DevOps engineers: units in images and dependency ordering.
- Network engineers: appliance service groups.
- Security practitioners: auditing drop-ins and enables.
- Support staff: "why did this start" is answered by dependencies.

## Debian and RHEL differences

| Item | Debian family | RHEL family |
|---|---|---|
| Default target | graphical on desktop, multi-user on server | multi-user |
| Unit dir | `/usr/lib/systemd/system` | `/usr/lib/systemd/system` |
| `systemctl` | same | same |

## Exercises

**Beginner.** List the active targets and state which one gives you a login prompt.

**Intermediate.** Show the dependency tree for `multi-user.target` and find one `Wants=` relationship.

**Challenge.** A service must start only after the network is reachable and must stop if the network unit fails. Write the two dependency lines and explain why ordering alone is not enough.

## Knowledge check

1. What is a unit?
2. What is a target?
3. What is the difference between `After=` and `Requires=`?
4. What does `enable --now` do?
5. How do you make a server boot to text mode?

## Summary and further reading

Units are the things systemd manages; targets group them. Ordering and requirement are independent properties, and `set-default` chooses what a boot reaches.

- `man 5 systemd.unit`, `man 5 systemd.target`, `man 1 systemctl`
- `man 7 systemd.special`

## Navigation

Previous: [nice and renice](09-nice-and-renice.md)
Next: [Writing a systemd service](11-writing-a-systemd-service.md)
Module: [Module 06 overview](README.md)
