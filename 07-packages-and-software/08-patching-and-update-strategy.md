---
title: Patching and update strategy
module: 07
lesson: 08
difficulty: intermediate
time: 30 minutes
prerequisites: [07-07]
---

# Patching and update strategy

| | |
|---|---|
| Difficulty | Intermediate |
| Estimated time | 30 minutes |
| Prerequisites | Lesson 07.07 |

## What you will be able to do

- Separate security updates from feature updates and justify the split.
- Plan a staged rollout with a maintenance window and a rollback point.
- Decide what must be restarted, and how to find out.
- State what live patching does and does not cover.

## Why it matters

Patching is the highest-value routine task an administrator performs, and the one most often done badly: everything at once, at an arbitrary time, with no rollback and no restart of the services that actually needed it.

A patch applied but not activated is a false sense of security.

## In plain language

Security patches close known holes; feature updates add or change behaviour. The first should be fast and predictable, the second slow and tested.

Rolling out to one machine before a hundred is the cheapest insurance available.

## Technically

- Debian: `apt list --upgradable`, `unattended-upgrades` for security only, `apt-mark hold` to freeze.
- RHEL: `dnf check-update`, `dnf updateinfo list security`, `dnf upgrade --security`, `dnf history undo` for rollback.
- Restart detection: `needrestart` (Debian), `dnf needs-restarting -r` (RHEL), `systemctl list-units --state=running` plus library checks.
- Live patching: kernel patches applied to a running kernel (kpatch, kernel-livepatch, Ubuntu Livepatch) covering specific CVEs, not arbitrary code.

A reboot is required when the kernel, a loaded module, or a core library such as glibc changes.

## Diagram

```mermaid
flowchart LR
    S[Security updates] --> T[Test ring]
    T --> P[Pilot hosts]
    P --> F[Fleet]
    F --> R[Verify restarts]
    R --> V[Record versions]
```

Fast for security, staged for everything, verified after.

## Commands

### What is pending

```bash
apt list --upgradable 2>/dev/null | head -10
dnf check-update --security | head -10
```

Line by line: the first lists upgradable packages on Debian; the second lists only security-relevant updates on RHEL, which is what you want in a maintenance window. Run whichever matches your system and read the counts before deciding anything.

### Applying, narrowly

```bash
sudo apt install --only-upgrade openssl
sudo dnf upgrade --security -y
sudo unattended-upgrade --dry-run -d | head -10
```

Line by line: single-package upgrades are how you patch one CVE quickly; `--security` limits dnf to security advisories; the dry run shows what unattended-upgrades would do before it does it.

### Restart detection

```bash
sudo needrestart -b 2>/dev/null | head -5
sudo dnf needs-restarting -r; echo "reboot-required=$?"
```

Line by line: both tools compare loaded libraries and running processes against files on disk, and report what must be restarted or whether a reboot is needed. Exit status 1 from `needs-restarting -r` means a reboot is required.

## Files and configuration

| Path | Purpose |
|---|---|
| `/etc/apt/apt.conf.d/50unattended-upgrades` | Security-only policy |
| `/etc/dnf/dnf.conf` | `installonly_limit` |
| `/etc/dnf/automatic.conf` | Automatic updates |
| `/var/log/unattended-upgrades/` | Automatic update log |
| `/var/log/dnf.log` | dnf transactions |

## Guided walkthrough

1. Inventory what is pending, separating security.

   ```bash
   sudo apt update >/dev/null && apt list --upgradable 2>/dev/null | wc -l
   sudo dnf updateinfo list security 2>/dev/null | wc -l
   ```

2. Patch a pilot host, not the fleet.

   ```bash
   sudo apt full-upgrade -y --dry-run | tail -5
   ```

3. Check what needs restarting.

   ```bash
   sudo needrestart -b 2>/dev/null | head -5
   ```

4. Record the new state.

   ```bash
   uname -r; dpkg-query -W openssl; rpm -q openssl-libs
   ```

## Common mistakes

### Patched but not restarted

Cause: the package updated, the running process still has the old library mapped.

Fix: `needrestart` or `needs-restarting`, then restart the affected services.

### Everything upgraded at once on a Friday

Cause: no staging and no window.

Fix: test ring, pilot, fleet, with a rollback point and a documented window.

### Automatic updates left unmonitored

Cause: enabled and forgotten.

Fix: alert on failures; an unattended upgrade that fails leaves the system half-patched.

### Live patching assumed to cover everything

Cause: vendor marketing.

Fix: live patches cover selected kernel CVEs; userspace and modules still need a reboot.

## Security notes

- Unpatched known vulnerabilities are the most common finding in real assessments.
- Holds and pins are the main reason a system silently stops receiving fixes; audit them monthly.
- A rollback plan that has never been tested is a plan, not a capability.
- Record kernel and package versions before and after each window; that record is your evidence.

## Who uses this

- System administrators: the monthly patch cycle.
- DevOps engineers: image rebuilds and pipeline scanning.
- Network engineers: firmware and appliance updates.
- Security practitioners: patch SLA compliance.
- Support staff: "why did it reboot" is answered here.

## Debian and RHEL differences

| Item | Debian family | RHEL family |
|---|---|---|
| Security listing | `apt list --upgradable` | `dnf updateinfo list security` |
| Security-only upgrade | `unattended-upgrades` | `dnf upgrade --security` |
| Restart check | `needrestart` | `dnf needs-restarting -r` |
| Rollback | none built in | `dnf history undo` |

## Exercises

**Beginner.** List pending updates on your system and count them.

**Intermediate.** Determine whether a reboot is required, and what else must be restarted.

**Challenge.** Write a patch policy for ten servers with a four-hour weekly window, covering staging, rollback, restart verification and evidence retention.

## Knowledge check

1. What distinguishes a security update?
2. Why stage a rollout?
3. What determines whether a reboot is needed?
4. What does live patching not cover?
5. Why are holds a patching risk?

## Summary and further reading

Security fast, features staged, restarts verified, versions recorded. Live patching is a partial answer to reboots, not a replacement for patching.

- `man 8 unattended-upgrade`, `man 8 dnf`, `man 1 needrestart`
- Ubuntu Livepatch: <https://ubuntu.com/security/livepatch>

## Navigation

Previous: [Building deb and rpm packages](07-building-deb-and-rpm-packages.md)
Next: [Third-party repositories and supply chain](09-third-party-repositories-and-supply-chain.md)
Module: [Module 07 overview](README.md)
