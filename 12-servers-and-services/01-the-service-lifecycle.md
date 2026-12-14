---
title: The service lifecycle
module: 12
lesson: 01
difficulty: beginner
time: 20 minutes
prerequisites: [11-15]
---

# The service lifecycle

| | |
|---|---|
| Difficulty | Beginner |
| Estimated time | 20 minutes |
| Prerequisites | Lesson 11.15 |

## What you will be able to do

- Apply a six-step checklist to any service you install.
- State where configuration lives and which copy wins.
- Remove a service completely, including its leftovers.

## Why it matters

Most service incidents come from a skipped step: a config edited in the wrong file, a service enabled but not started, a package installed for an experiment and never removed. The checklist is the same for nginx, PostgreSQL and a vendor daemon.

## In plain language

Install it, configure it, validate it, start it, enable it, document it. Removal reverses it.

## Technically

| Step | Check |
|---|---|
| Install | Package, or from an official repository |
| Configure | One source of truth per setting |
| Validate | The tool's own `-t` or `configtest` |
| Start | `systemctl start`, then verify listening |
| Enable | `systemctl enable`, so it survives reboot |
| Document | Port, paths, owner, upgrade route |

Configuration precedence: drop-ins override main files, later includes override earlier ones, and distribution defaults live in `/usr/lib` rather than `/etc`.

## Diagram

```mermaid
flowchart LR
    I[install] --> C[configure]
    C --> V[validate]
    V --> S[start]
    S --> E[enable]
    E --> D[document]
```

Never skip validate: it is the cheapest step and the one that prevents outages.

## Commands

### A service, checked end to end

```bash
systemctl is-active nginx; systemctl is-enabled nginx
ss -tlnp | grep -E ':80|:443'
nginx -t
```

Line by line: active and enabled answer different questions; the socket table proves it is listening; `-t` proves the configuration parses. All four are needed before you call it done.

## Files and configuration

| Path | Purpose |
|---|---|
| `/etc/<service>/` | Configuration |
| `/usr/lib/<service>/` | Package defaults, do not edit |
| `/var/log/<service>/` | Logs |
| `/var/lib/<service>/` | State and data |
| `/etc/systemd/system/<unit>.d/` | Drop-in overrides |

## Guided walkthrough

1. Install and check defaults before editing.

   ```bash
   sudo apt install -y nginx; systemctl is-enabled nginx; nginx -t
   ```

2. Find which file is authoritative.

   ```bash
   nginx -T 2>/dev/null | grep -E '^# configuration file' | head -5
   ```

3. Change one setting through a drop-in rather than the main file.

4. Remove completely and verify.

   ```bash
   sudo apt purge -y nginx; ss -tlnp | grep ':80' || echo "port free"
   ```

## Common mistakes

### Enabled but not started

Cause: `enable` looks like `start`.

Fix: `systemctl enable --now`.

### Two sources of truth

Cause: an old file still present.

Fix: `nginx -T` / `apache2ctl -S` show what is actually loaded.

### Removal leaves data and users

Cause: `apt remove` keeps config.

Fix: `purge`, then check for leftover users, directories and cron entries.

## Security notes

- A service listening on `0.0.0.0` is exposed on every interface; bind deliberately.
- Default pages and sample configuration are a fingerprint; remove them.
- Service accounts should have no shell and no interactive login.
- Every enabled service is an attack surface that must be patched.

## Who uses this

- System administrators: the daily loop.
- DevOps engineers: images and deployment units.
- Network engineers: appliance daemons.
- Security practitioners: inventory of exposed services.
- Support staff: "is it installed" answered properly.

## Debian and RHEL differences

| Item | Debian family | RHEL family |
|---|---|---|
| Package manager | `apt` | `dnf` |
| Service tool | `systemctl` | `systemctl` |
| Firewall | `ufw` or `nftables` | `firewalld` |

## Exercises

**Beginner.** Take one installed service through the six steps and record each result.

**Intermediate.** Show which configuration files a service actually loads, and identify an unused one to remove.

**Challenge.** Write the checklist as a script that fails when a step is skipped.

## Knowledge check

1. What do `is-active` and `is-enabled` each tell you?
2. Why validate before starting?
3. Where do package defaults live?
4. What does `purge` remove that `remove` does not?
5. Why should a service account have no shell?

## Summary and further reading

Six steps, every time: install, configure, validate, start, enable, document. Validate before you restart, and remove everything when you are done.

- `man 1 systemctl`, `man 5 systemd.unit`
- `man 8 nginx`

## Navigation

Previous: [Module 11 overview](../11-shell-scripting/README.md)
Next: [Nginx](02-nginx.md)
Module: [Module 12 overview](README.md)
