---
title: Kernel versus distribution
module: 01
lesson: 03
difficulty: beginner
time: 25 minutes
prerequisites: [01-02]
---

# Kernel versus distribution

| | |
|---|---|
| Difficulty | Beginner |
| Estimated time | 25 minutes |
| Prerequisites | Lesson 01.02 |

## What you will be able to do

- Separate what the kernel provides from what the distribution adds.
- Explain why the kernel version and the distribution version are different numbers.
- Describe how a distribution kernel differs from the upstream kernel.
- Decide whether a problem is a kernel problem or a distribution problem.

## Why it matters

A vendor says "upgrade your kernel". The distribution ships its own kernel package, with backported fixes and a version number that looks old. An administrator who does not know this either skips security fixes because the version number looks unchanged, or installs an upstream kernel by hand and breaks the boot.

Knowing the split also explains support: the kernel project supports its releases for a short time; the distribution supports its kernel for years, by backporting fixes rather than changing version.

## In plain language

The kernel is the engine. The distribution is the car built around it: seats, dashboard, fuel system, warranty.

Two cars can use the same engine and feel completely different. If the engine has a fault, the car maker fixes it under warranty; you do not normally phone the engine factory.

## Technically

The kernel provides: process scheduling, memory management, filesystems, the network stack, device drivers and the system call interface. It is one program, loaded at boot, with loadable modules for drivers and optional features.

A distribution provides everything else:

| Layer | Provided by the distribution |
|---|---|
| Userspace tools | Shell, coreutils, editors, compilers |
| Libraries | C library, TLS, compression |
| Package manager | `apt` or `dnf`, repositories, signing keys |
| Init and services | systemd units, default services |
| Configuration | `/etc` defaults, security policy |
| Kernel packaging | A patched kernel, its modules, firmware |
| Support | Security updates, backports, lifecycle |

A **distribution kernel** is the upstream kernel plus a patch set, built with a configuration the distribution supports, packaged with modules and firmware. Ubuntu's `-generic` kernel and Red Hat's `kernel` package are both this. Distribution kernels often carry a version number lower than upstream stable while containing security fixes backported from later releases.

The kernel's **command line** comes from the bootloader and can be inspected at runtime. **Modules** are separate object files loaded on demand, which is why a system can support hardware it did not need at boot.

## Diagram

```mermaid
flowchart TD
    U[Upstream kernel, kernel.org] --> P[Distribution patch set and configuration]
    P --> K[Distribution kernel package]
    K --> B["/boot kernel image and initramfs"]
    K --> M["/lib/modules modules and firmware"]
    D[Distribution userspace] --> S[Shell, tools, libraries]
    D --> PM[Package manager and repositories]
    B --> R[Running system]
    M --> R
    S --> R
    PM --> R
```

The kernel image and its modules come from one package set; userspace comes from thousands of others. Neither is complete without the other.

## Commands

### uname -r

Purpose: the kernel release you are actually running.

```bash
uname -r
```

```text
6.18.58.1-microsoft-standard-WSL2
```

This machine is WSL: the kernel comes from Microsoft and is updated with Windows, not by `apt`. That is why the next two commands show what they do.

### ls /lib/modules

Purpose: the module trees installed for each kernel version.

```bash
ls /lib/modules
```

```text
6.18.54.1-microsoft-standard-WSL2
6.18.58.1-microsoft-standard-WSL2
```

Line by line: two versions, because the Windows-side kernel was updated and the old module tree was left behind. On a normal server you would see one directory per installed kernel package, for example `6.8.0-31-generic` and `6.8.0-45-generic` after an update. Keeping the previous kernel installed is deliberate: it is how you recover from an update that will not boot.

### dpkg -l on kernel packages

Purpose: show which distribution kernel packages are installed.

```bash
dpkg -l | grep '^ii  linux-image'
```

On this WSL system the command produced no output, because there is no distribution kernel package: the kernel belongs to Windows. On an installed Ubuntu server the same command lists one or more `linux-image-<version>-generic` packages, and on Rocky `rpm -q kernel` lists the kernel packages instead.

That empty result is the cleanest demonstration in this course of the kernel/distribution split. Same userspace, different kernel supplier.

### ls /boot

Purpose: the boot files the distribution installed.

```bash
ls /boot
```

On this WSL system `/boot` is empty; on a server it holds `vmlinuz-<version>`, `initrd.img-<version>`, `config-<version>` and `System.map-<version>`, plus the bootloader configuration. Module 06 walks through each of those files in the boot process.

## Files and configuration

| Path | Purpose |
|---|---|
| `/boot/vmlinuz-<version>` | Compressed kernel image |
| `/boot/initrd.img-<version>` | Initial ramdisk: drivers needed before the real root is mounted |
| `/boot/config-<version>` | The configuration the kernel was built with |
| `/lib/modules/<version>/` | Loadable modules and their metadata |
| `/etc/default/grub` | Bootloader configuration on Debian-family systems |
| `/boot/grub2/grub.cfg` | Generated bootloader configuration on RHEL-family systems |

| Kernel version source | Where to look |
|---|---|
| Running kernel | `uname -r` |
| Installed kernels | `ls /lib/modules`, `dpkg -l`, `rpm -q kernel` |
| Upstream release | kernel.org |
| Distribution support statement | The distribution's release notes |

## Guided walkthrough

1. Record the running kernel.

   ```bash
   uname -r
   ```

2. List installed module trees and compare versions.

   ```bash
   ls /lib/modules
   ```

3. Check whether a distribution kernel package exists on this machine.

   ```bash
   dpkg -l | grep '^ii  linux-image' || echo "no distribution kernel package"
   ```

4. Look at the boot directory.

   ```bash
   ls -l /boot
   ```

5. Read the configuration the kernel reports about itself.

   ```bash
   cat /proc/version
   ```

6. On a server with a distribution kernel, confirm the package version differs from `uname -r` if a newer kernel is installed but not booted. That difference is normal and is the first thing to check when a fix "did not apply".

## Common mistakes

### Assuming an old version number means a missing security fix

Cause: comparing `uname -r` with kernel.org and concluding the system is behind.

Fix: compare the distribution's changelog and package version. Distribution kernels carry backported fixes; the version string is not the whole story.

### Removing the older kernel to save space

Cause: `/boot` filling up after several updates.

Fix: keep at least one previous kernel. Remove only kernels the package manager marks as removable, and never the running one.

### Installing an upstream kernel by hand

Cause: a tutorial for newer hardware support.

Fix: this is a distribution decision, not a lesson exercise. It bypasses packaging, may break module signing and will not be patched with the rest of the system.

## Security notes

- Kernel updates usually require a reboot to take effect; live patching exists but is a distribution feature, not a default.
- Loadable modules run in kernel space. Only load signed modules from packages you trust.
- The boot command line can disable protections. Check `/proc/cmdline` on a hardened system.
- Secure Boot verifies the bootloader and kernel signature; third-party modules must be signed to load.

## Who uses this

- System administrators: plan kernel updates as reboots, with a fallback kernel installed.
- DevOps engineers: container hosts pin kernels that affect every container on them.
- Network engineers: kernel network parameters and driver versions decide throughput.
- Security practitioners: kernel version and live-patch status are standard audit questions.
- Support staff: "which kernel" is a distinct question from "which distribution version".

## Debian and RHEL differences

| Task | Debian family | RHEL family |
|---|---|---|
| List installed kernels | `dpkg -l 'linux-image-*'` | `rpm -q kernel` |
| Kernel package | `linux-image-<version>-generic` | `kernel`, `kernel-core`, `kernel-modules` |
| Boot config | `/etc/default/grub` | `/etc/default/grub` and `grubby` |
| Live patching | Ubuntu Livepatch with a subscription | `kpatch` |

## Exercises

**Beginner.** Record `uname -r`, the contents of `/lib/modules` and the contents of `/boot` on your lab machine, and state which of them came from the distribution.

**Intermediate.** Find the kernel package version on an Ubuntu VM and compare it with `uname -r`. If they differ, explain why.

**Challenge.** A vendor requires kernel 6.12 or newer. Write the questions you would ask before upgrading, covering support, modules, Secure Boot and rollback.

## Knowledge check

1. Which five jobs does the kernel do, and which does the distribution do?
2. Why can a distribution kernel have a lower version number than upstream stable and still be patched?
3. Why keep more than one kernel installed?
4. What does an empty `/boot` on WSL tell you?
5. Where do you look up support for a specific kernel on a specific distribution?

## Summary and further reading

The kernel manages hardware and processes; the distribution packages it, patches it and supports it for years. Version numbers on the two are not comparable, and the difference is why "upgrade your kernel" means something precise on a managed system.

- kernel.org releases: <https://www.kernel.org/>
- Ubuntu kernel documentation: <https://documentation.ubuntu.com/server/>
- Red Hat kernel documentation: <https://docs.redhat.com/>

## Navigation

Previous: [Unix, GNU and Linux history](02-unix-gnu-and-linux-history.md)
Next: [Distribution families and release models](04-distribution-families-and-release-models.md)
Module: [Module 01 overview](README.md)
