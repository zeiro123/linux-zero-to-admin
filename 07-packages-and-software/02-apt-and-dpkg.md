---
title: apt and dpkg
module: 07
lesson: 02
difficulty: beginner
time: 30 minutes
prerequisites: [07-01]
---

# apt and dpkg

| | |
|---|---|
| Difficulty | Beginner |
| Estimated time | 30 minutes |
| Prerequisites | Lesson 07.01 |

## What you will be able to do

- Distinguish `update` from `upgrade` and know which one touches packages.
- Install, remove, purge and hold packages without leaving debris.
- Query the database for files, owners and available versions.
- Repair a package left half-configured.

## Why it matters

`apt update` and `apt upgrade` are confused more often than any other pair of commands in Linux. The first refreshes the catalogue; the second changes the system. A maintenance window that runs only the first changes nothing.

Remove versus purge is the second trap: the record stays behind, and the configuration with it.

## In plain language

`dpkg` works on package files: it unpacks them and records them. `apt` works on repositories: it downloads the catalogue, resolves dependencies and calls `dpkg` to do the unpacking.

apt decides, dpkg acts.

## Technically

- `apt update` downloads indexes from the repositories. No package is installed or upgraded.
- `apt upgrade` installs newer versions of installed packages but never removes a package to satisfy a dependency.
- `apt full-upgrade` may remove packages to resolve dependencies.
- `dpkg -i file.deb` installs a local file without resolving dependencies.
- `apt install ./file.deb` installs a local file and resolves its dependencies.

Removal states: `rc` means removed but configuration files remain; `ii` means installed; `iU` and `iF` mean unpacked or half-configured.

## Diagram

```mermaid
flowchart LR
    U["apt update"] --> I[Index refreshed]
    I --> G["apt upgrade"]
    G --> D[dpkg unpacks]
    D --> S[(status database)]
    L["dpkg -i file.deb"] --> S
```

apt reads the index and calls dpkg; dpkg only ever sees files.

## Commands

### Version and origin

```bash
apt-cache policy bc
```

```text
bc:
  Installed: 1.07.1-4build1
  Candidate: 1.07.1-4build1
  Version table:
 *** 1.07.1-4build1 500
        500 http://archive.ubuntu.com/ubuntu resolute/main amd64 Packages
```

Line by line: `Installed` is what is on disk, `Candidate` is what apt would install, and the table shows which repository offers which version with its priority (500 is the normal value for a distribution repository). This is the command that answers "where did this come from".

### Files and owners

```bash
dpkg -L bc | head -5
dpkg -S /usr/bin/bc
```

```text
/.
/usr
/usr/bin
/usr/bin/bc
/usr/share
bc: /usr/bin/bc
```

Line by line: `-L` lists what the package installed; `-S` maps a path back to its package. Together they answer "what did this install" and "who owns this file".

### Holds

```bash
apt-mark hold bc; apt-mark showhold; apt-mark unhold bc
```

```text
bc set on hold.
bc
unheld
```

Line by line: a hold prevents an upgrade. It is silent in `apt upgrade` output unless you ask, which is why `showhold` belongs in any upgrade review.

### Remove versus purge

```bash
apt-get remove -y bc; dpkg -l bc | tail -1
apt-get purge -y bc
```

```text
rc  bc   1.07.1-4build1   amd64   GNU bc arbitrary precision calculator language
```

Line by line: after `remove`, the state is `rc`: configuration files remain in `/etc`. `purge` then deletes them and the record becomes `un`. On a server, `rc` packages are the reason a reinstalled service comes back with old settings.

## Files and configuration

| Path | Purpose |
|---|---|
| `/etc/apt/sources.list.d/` | Repository definitions |
| `/var/lib/apt/lists/` | Downloaded indexes |
| `/var/cache/apt/archives/` | Cached `.deb` files |
| `/var/lib/dpkg/status` | Installed state |
| `/etc/apt/preferences.d/` | Pinning |

## Guided walkthrough

1. Refresh the index and confirm it changed.

   ```bash
   sudo apt update | tail -3
   ```

2. See what would be upgraded, without doing it.

   ```bash
   apt list --upgradable 2>/dev/null | head -5
   ```

3. Simulate an install.

   ```bash
   apt install -s bc | tail -4
   ```

4. Repair a broken state.

   ```bash
   sudo dpkg --configure -a
   sudo apt --fix-broken install
   ```

5. Clean the cache deliberately.

   ```bash
   sudo apt clean; du -sh /var/cache/apt/archives 2>/dev/null
   ```

## Common mistakes

### `apt update` run, nothing upgraded

Cause: update only refreshes indexes.

Fix: `apt upgrade` or `apt full-upgrade` afterwards; they are two steps by design.

### `dpkg -i` leaves unmet dependencies

Cause: dpkg does not resolve dependencies.

Fix: `sudo apt --fix-broken install`, or use `apt install ./file.deb` next time.

### A package will not upgrade

Cause: it is held, or pinned to a lower version.

Fix: `apt-mark showhold`, `apt-cache policy <pkg>`.

### `E: Unmet dependencies. Try 'apt --fix-broken install'`

Cause: a half-finished operation, often a full disk.

Fix: fix the disk first, then `--fix-broken`; running it with no space loops.

## Security notes

- `apt update` is not optional before patching; an old index can install an old, vulnerable version.
- Holds are a common cause of unpatched packages; review them in every audit.
- `apt-key` is deprecated and removed in current releases; keys belong in `/etc/apt/keyrings/` and are referenced with `Signed-By`.
- Third-party `.deb` files run maintainer scripts as root on install.

## Who uses this

- System administrators: patch cycles and package state.
- DevOps engineers: image builds and pinned versions.
- Network engineers: appliance upgrades.
- Security practitioners: patch verification.
- Support staff: "the update did not apply".

## Debian and RHEL differences

| Item | Debian family | RHEL family |
|---|---|---|
| Refresh index | `apt update` | `dnf check-update` |
| Upgrade | `apt upgrade` | `dnf upgrade` |
| Local file | `dpkg -i` / `apt install ./f.deb` | `rpm -ivh` / `dnf install ./f.rpm` |
| Remove config | `purge` | `dnf remove` removes config for most |

## Exercises

**Beginner.** Show the installed and candidate versions of one package and its repository.

**Intermediate.** Install a package, hold it, prove an upgrade would skip it, then unhold it.

**Challenge.** A service was removed with `apt remove` and reinstalled, and it came back with the old configuration. Explain why, and state the two commands that would have avoided it.

## Knowledge check

1. What does `apt update` change?
2. What does `apt upgrade` not do?
3. What does the `rc` state mean?
4. How do you resolve dependencies for a local `.deb`?
5. Where do apt keys belong now?

## Summary and further reading

apt resolves and dpkg acts. Update refreshes, upgrade changes, remove keeps configuration, purge does not. Query with `policy`, `-L` and `-S` before changing anything.

- `man 8 apt`, `man 1 dpkg`, `man 5 sources.list`
- `man 8 apt-mark`

## Navigation

Previous: [Package management concepts](01-package-management-concepts.md)
Next: [dnf and rpm](03-dnf-and-rpm.md)
Module: [Module 07 overview](README.md)
