---
title: snap and flatpak
module: 07
lesson: 05
difficulty: beginner
time: 20 minutes
prerequisites: [07-04]
---

# snap and flatpak

| | |
|---|---|
| Difficulty | Beginner |
| Estimated time | 20 minutes |
| Prerequisites | Lesson 07.04 |

## What you will be able to do

- Explain what problem sandboxed packaging solves.
- Describe channels and remotes at a level that lets you choose safely.
- State the disk and update trade-offs honestly.
- Decide when a distribution package is the better choice.

## Why it matters

Distribution packages are built against the distribution's libraries, which is why they are small and why a version bump of one library can break several applications. Snap and flatpak bundle their runtime instead, so the application works the same on any distribution, at the cost of size and a second update mechanism.

Most administrators end up with both, and the right answer is usually "distribution package unless you have a specific reason".

## In plain language

A flatpak or snap is an application packaged with its dependencies inside a sandbox, shipped by its vendor rather than the distribution.

It updates itself, from its own store, on its own schedule.

## Technically

- **Flatpak**: runtimes shared between applications, applications in per-user or system installation, sandbox via bubblewrap, permissions declared in the manifest and adjustable with `flatpak override`.
- **Snap**: squashfs images mounted on demand, automatic refreshes, channels (`stable`, `candidate`, `beta`, `edge`), interfaces granting access to system resources, `snap connections` to inspect them.

Both add their own daemon or mount mechanism, their own update path and their own disk footprint. Both can be pinned to a channel or held back from updates, with different mechanisms.

## Diagram

```mermaid
flowchart LR
    A[Application] --> R[Bundled runtime]
    R --> S[Sandbox]
    S --> D[Distribution kernel]
    U[Vendor store] --> A
```

A parallel delivery path beside the distribution's own.

## Commands

### Presence, honestly checked

```bash
command -v snap flatpak
```

```text
```

Line by line: on the minimal images used for this module, both commands are absent, so no capture of their output is possible here. snapd also does not run inside a plain container because it needs systemd and mount privileges. Everything in this lesson is therefore the documented model, with commands to run on a full VM. This is a stated limitation, not a gap in the procedure.

### On a VM with each installed

```bash
snap list
snap info firefox | head -12
sudo snap refresh --list
flatpak remotes
flatpak list --columns=application,origin,ref
flatpak permissions
```

Line by line: `snap info` shows the channels and their versions, which is how you decide between `stable` and `candidate`; `flatpak remotes` shows which stores are configured, normally `flathub`; `flatpak permissions` shows what a sandbox is actually allowed to reach.

## Files and configuration

| Path | Purpose |
|---|---|
| `/snap/` | Mounted snap images |
| `/var/lib/snapd/` | Snap state and seeds |
| `/var/lib/flatpak/` | System flatpak installations |
| `~/.local/share/flatpak/` | Per-user installations |
| `/var/lib/flatpak/overrides/` | Sandbox overrides |

## Guided walkthrough

1. Check whether either is present before planning around it.

   ```bash
   command -v snap flatpak || echo "neither installed"
   ```

2. On a VM, read the channels before installing anything.

   ```bash
   snap info <name> | sed -n '1,12p'
   ```

3. Install, then inspect the permissions that were granted.

   ```bash
   sudo flatpak install flathub <app>; flatpak permissions <app>
   ```

4. Hold updates deliberately while testing.

   ```bash
   sudo snap refresh --hold=168h <name>
   ```

## Common mistakes

### Duplicate applications from two sources

Cause: a distribution package and a snap or flatpak of the same application, both installed.

Fix: choose one per application; the second copy is a second update path and a second vulnerability surface.

### Snap refresh restarts a service mid-day

Cause: automatic refresh has its own schedule.

Fix: schedule refreshes outside business hours, or hold during critical periods.

### Sandbox blocks a legitimate path

Cause: flatpak's default filesystem access is minimal.

Fix: `flatpak override --user --filesystem=...`, scoped to the application, not `--filesystem=host`.

### Disk fills after installing a few applications

Cause: runtimes are large and duplicated per application in some cases.

Fix: check `du -sh` per runtime and prefer shared runtimes; remove unused applications and `flatpak uninstall --unused`.

## Security notes

- Sandboxes are only as strong as their permissions; `--filesystem=host` removes most of the benefit.
- Vendor stores are a separate trust relationship from your distribution: you are trusting the vendor, not just the packager.
- Auto-updates can introduce regressions without a maintenance window; hold deliberately when it matters.
- Snap and flatpak can bypass distribution patch processes, so inventory them with everything else.

## Who uses this

- System administrators: controlling which delivery mechanisms exist.
- DevOps engineers: application distribution and version pinning.
- Network engineers: appliance software rarely uses either.
- Security practitioners: sandbox review and inventory.
- Support staff: "the app is a different version than the package".

## Debian and RHEL differences

| Item | Debian family | RHEL family |
|---|---|---|
| snap | available, not default | available via EPEL, not default |
| flatpak | in repositories | in repositories |
| Default preference | distribution packages | distribution packages |

## Exercises

**Beginner.** State whether snap or flatpak is available on your system, with the command that proves it.

**Intermediate.** On a VM, compare the installed size of an application from the distribution and from flatpak.

**Challenge.** An application must be version-pinned for six months and must not auto-update. Write the plan for each packaging mechanism and state which you would choose.

## Knowledge check

1. What does sandboxed packaging bundle?
2. What is a channel?
3. What is a flatpak remote?
4. What is the main cost of bundling?
5. When is a distribution package better?

## Summary and further reading

Snap and flatpak trade size and a second update path for consistency and vendor control. Use them deliberately, scope their permissions, and keep one source per application.

- `man 1 snap`, `man 1 flatpak`, `man 5 flatpak-override`
- Flatpak documentation: <https://docs.flatpak.org/>

## Navigation

Previous: [Repositories and signing keys](04-repositories-and-signing-keys.md)
Next: [Building from source](06-building-from-source.md)
Module: [Module 07 overview](README.md)
