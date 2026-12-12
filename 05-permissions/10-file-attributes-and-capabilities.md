---
title: File attributes and capabilities
module: 05
lesson: 10
difficulty: intermediate
time: 25 minutes
prerequisites: [05-09]
---

# File attributes and capabilities

| | |
|---|---|
| Difficulty | Intermediate |
| Estimated time | 25 minutes |
| Prerequisites | Lesson 05.09 |

## What you will be able to do

- Set and read filesystem attributes, and know which filesystems support them.
- Explain immutable and append-only as defences against tampering.
- Grant one kernel privilege to a program with a capability instead of SUID.
- Audit capabilities across a system.

## Why it matters

An immutable file cannot be changed even by root, which stops a compromised service from rewriting a configuration or a binary. A capability lets a service bind port 443 without being root, which removes a whole class of escalation from a web server.

Both are narrower than the alternatives: `chattr` is narrower than "make the filesystem read-only", and a capability is much narrower than SUID root.

## In plain language

Attributes are extra flags a file can carry, such as "do not modify me".

Capabilities are a way to hand a program one specific power, like a key to one door rather than the master key.

## Technically

`chattr` sets inode flags interpreted by the filesystem, not the permission bits. Common ones: `i` immutable (no modify, no delete, no rename, no link), `a` append-only, `e` extent format (informational, set by ext4). Support depends on the filesystem: ext4, XFS and Btrfs support them; overlayfs and many network filesystems do not.

Capabilities split root's privileges into units such as `CAP_NET_BIND_SERVICE`, `CAP_NET_RAW` and `CAP_DAC_OVERRIDE`. A binary can carry file capabilities (`setcap`), which are applied to the process at execution. They appear as a trailing `+` in `ls -l` on some tools, and are read with `getcap`.

Capabilities are the modern alternative to SUID for many cases: narrower, and auditable.

## Diagram

```mermaid
flowchart LR
    R[root privileges] --> C1[CAP_NET_BIND_SERVICE]
    R --> C2[CAP_NET_RAW]
    R --> C3[CAP_DAC_OVERRIDE]
    C1 --> B[binary: setcap cap_net_bind_service+ep]
    B --> P[process gets only that power]
```

One privilege instead of all of them.

## Commands

### Attributes

```bash
chattr +i file.txt
lsattr file.txt
```

On the lab host the first command failed:

```text
chattr: Operation not permitted while setting flags on file.txt
--------------e------- file.txt
```

Line by line: the filesystem in the container is an overlay, which does not support the immutable flag, so the kernel refused. `lsattr` still shows the `e` flag, which is the extent marker on ext4-family filesystems and is informational. This is a real limitation to know: attributes are a filesystem feature, not a kernel-wide one.

On ext4 or XFS the same commands would show `----i---------e------- file.txt`, and `echo more >> file.txt` would fail with `Operation not permitted` until `chattr -i`.

### Capabilities

```bash
setcap cap_net_bind_service+ep /srv/true-cap
getcap /srv/true-cap
ls -l /srv/true-cap
```

```text
/srv/true-cap cap_net_bind_service=ep
-rwxr-xr-x+ 1 root root 35664 ...
```

Line by line: `+ep` sets the capability in the effective and permitted sets; `getcap` reads it back; the trailing `+` in the listing marks the presence of a capability or ACL. The binary now has one privilege, not root.

## Files and configuration

| Command or flag | Effect |
|---|---|
| `chattr +i` | Immutable |
| `chattr +a` | Append-only |
| `lsattr` | List attributes |
| `getcap -r /` | Audit capabilities recursively |
| `setcap -r` | Remove capabilities |
| `/proc/<pid>/status` | `CapEff` shows a process's effective set |

## Guided walkthrough

1. Check whether your filesystem supports attributes.

   ```bash
   findmnt -no FSTYPE -T /tmp; touch /tmp/attr; chattr +i /tmp/attr 2>&1; lsattr /tmp/attr 2>&1
   ```

2. On ext4 or XFS, prove immutability.

   ```bash
   sudo chattr +i /etc/hostname; echo x | sudo tee -a /etc/hostname; sudo chattr -i /etc/hostname
   ```

3. Give a binary one capability and read it back.

   ```bash
   cp /bin/true /tmp/true-cap; sudo setcap cap_net_bind_service+ep /tmp/true-cap; getcap /tmp/true-cap
   ```

4. Audit for capabilities on the system.

   ```bash
   sudo getcap -r / 2>/dev/null | head -10
   ```

## Common mistakes

### `chattr: Operation not permitted`

Cause: the filesystem does not support the flag, or the file is on overlayfs or a network mount.

Fix: apply on ext4 or XFS; check with `findmnt -no FSTYPE`.

### `setcap: command not found`

Cause: the capability tools are in a separate package.

Fix: install `libcap2-bin` (Debian) or `libcap` (RHEL).

### Immutable file breaks an application that must write it

Cause: `chattr +i` applied to a file the service updates.

Fix: use append-only (`+a`) where the service only appends, and document the flag.

### Capabilities lost after an upgrade

Cause: replacing the binary removes its capabilities.

Fix: re-apply in a package post-install script or configuration management.

## Security notes

- Immutable files are a good defence for binaries and configuration, but they also impede incident response; document them.
- A binary with `cap_dac_override` is effectively root for file access; treat file capabilities as privileged.
- `getcap -r /` during an audit finds unexpected grants, which are a persistence technique.
- Capabilities are preserved by `cp -a` in some cases and lost in others; verify after deployment.

## Who uses this

- System administrators: protecting critical configuration and auditing privileges.
- DevOps engineers: binding low ports without root in containers.
- Network engineers: appliances that need raw sockets without full root.
- Security practitioners: capability grants are a precise privilege audit.
- Support staff: "the service cannot change its config" may be an attribute.

## Debian and RHEL differences

| Item | Debian family | RHEL family |
|---|---|---|
| Capability tools package | `libcap2-bin` | `libcap` |
| `setcap` location | `/usr/sbin/setcap` | `/usr/sbin/setcap` |
| Attribute support | ext4, XFS | XFS default, ext4 |

## Exercises

**Beginner.** Check which filesystem your `/tmp` is on and whether it supports `chattr`.

**Intermediate.** Give a copy of a binary the capability to bind a low port, and prove it is not SUID.

**Challenge.** A service must bind port 443, read one directory it does not own, and never run as root. Write the capability set, the alternative using a reverse proxy, and one risk of each.

## Knowledge check

1. What does `chattr +i` prevent?
2. Why did it fail in the lab container?
3. What does a capability grant?
4. How do you read file capabilities?
5. Why is a capability narrower than SUID?

## Summary and further reading

Attributes are filesystem flags such as immutable; capabilities split root into units that can be granted to one binary. Both are narrower than the blunt alternatives, and both are worth auditing.

- `man 1 chattr`, `man 1 lsattr`
- `man 7 capabilities`, `man 8 setcap`, `man 8 getcap`

## Navigation

Previous: [Access control lists](09-access-control-lists.md)
Next: [Module 06: Processes and boot](../06-processes-and-boot/README.md)
Module: [Module 05 overview](README.md)
