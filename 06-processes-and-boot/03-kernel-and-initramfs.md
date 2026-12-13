---
title: The kernel and initramfs
module: 06
lesson: 03
difficulty: intermediate
time: 25 minutes
prerequisites: [06-02]
---

# The kernel and initramfs

| | |
|---|---|
| Difficulty | Intermediate |
| Estimated time | 25 minutes |
| Prerequisites | Lesson 06.02 |

## What you will be able to do

- Explain what the kernel does in the first second and what it needs first.
- State why an initramfs exists and what it must contain.
- Read `uname`, `/proc/version` and module state.
- Regenerate an initramfs and know when that is required.

## Why it matters

The kernel is the program that owns the hardware, and the initramfs is the temporary filesystem it needs before it can reach the real root. Most "kernel panic" and "unable to mount root" incidents are initramfs problems, not kernel problems.

Storage drivers, filesystem modules and encryption tools must be in the initramfs or the kernel cannot find the root filesystem at all.

## In plain language

The kernel has no drivers built in for everything. It loads a small archive into memory, which contains just enough drivers and tools to find the real root and hand over.

That archive is the initramfs.

## Technically

The bootloader loads the kernel image and an initramfs archive. The kernel unpacks the archive into a `tmpfs`, executes `/init` from it, and that program loads the modules needed to mount the real root, then switches root and executes the real init.

Modules are loadable kernel code, normally under `/lib/modules/$(uname -r)`. If a module needed for the root device is missing from the initramfs, boot fails before systemd exists.

## Diagram

```mermaid
flowchart LR
    B[Bootloader] --> K[Kernel image]
    B --> I[initramfs archive]
    I --> T[tmpfs unpacked]
    T --> N["/init runs"]
    N --> M[Load storage modules]
    M --> R[Mount real root]
    R --> S[exec systemd]
```

The initramfs is discarded once the real root is mounted.

## Commands

### Kernel identity

```bash
uname -r; uname -a | cut -c1-80
```

Line by line: `-r` prints the release, which is the directory name under `/lib/modules`; `-a` adds build and architecture details.

### Modules

```bash
ls /lib/modules/$(uname -r) | head -5
lsmod | head -5
```

Line by line: the first lists what is available for this kernel; the second lists what is currently loaded. `lsmod` reads `/proc/modules`.

### The initramfs the bootloader used

```bash
tr ' ' '\n' < /proc/cmdline | grep -E 'initrd|root='
ls -lh /boot/initrd.img* 2>/dev/null | head -3
```

Line by line: the command line names the archive; the second command shows the files on disk. On this host the parameter is `initrd=\initrd.img`, the WSL convention.

## Files and configuration

| Path | Purpose |
|---|---|
| `/boot/vmlinuz-<release>` | Kernel image, Debian naming |
| `/boot/initrd.img-<release>` | Initramfs, Debian naming |
| `/boot/initramfs-<release>.img` | Initramfs, RHEL naming |
| `/lib/modules/<release>/` | Modules for that kernel |
| `/etc/initramfs-tools/` | Debian initramfs configuration |
| `/etc/dracut.conf.d/` | RHEL dracut configuration |

## Guided walkthrough

1. Record the running kernel.

   ```bash
   uname -r
   ```

2. List the modules available for it.

   ```bash
   ls /lib/modules/"$(uname -r)"/kernel/fs | head -6
   ```

3. Inspect the archive contents without extracting.

   ```bash
   lsinitramfs /boot/initrd.img-"$(uname -r)" 2>/dev/null | head -8 || echo "lsinitramfs not installed"
   ```

4. Regenerate, in a lab VM, after adding a storage driver.

   ```bash
   sudo update-initramfs -u -k all      # Debian
   sudo dracut --force                  # RHEL
   ```

## Common mistakes

### `Unable to mount root fs`

Cause: the storage or filesystem module is missing from the initramfs, common after moving a disk to different hardware or adding LVM or encryption.

Fix: boot a rescue kernel, add the module to the initramfs configuration, regenerate.

### Kernel updated, modules not

Cause: a partial upgrade left `/lib/modules` and the running kernel out of step.

Fix: boot the matching kernel, or reinstall the kernel package; never delete an old kernel before the new one boots.

### `/boot` full

Cause: old kernels accumulate on a small partition.

Fix: remove the oldest kernels by package, not by `rm`; keep two.

## Security notes

- Unsigned kernel modules can be loaded unless module signature enforcement is on; check `/proc/sys/kernel/modules_disabled` policy and Secure Boot state.
- `kernel.modules_disabled=1` after boot prevents any further module loading, a strong hardening step on fixed hardware.
- An initramfs is a writable archive at build time; anyone who can modify it controls the boot.
- Kernel parameters such as `init=` are a recovery tool and an escalation path.

## Who uses this

- System administrators: kernel upgrades, module problems, initramfs regeneration.
- DevOps engineers: custom kernels and drivers in images.
- Network engineers: appliance kernels and NIC drivers.
- Security practitioners: module signing and boot integrity.
- Support staff: "kernel panic" is usually this lesson.

## Debian and RHEL differences

| Item | Debian family | RHEL family |
|---|---|---|
| Regenerate initramfs | `update-initramfs -u` | `dracut --force` |
| Tooling | `initramfs-tools` | `dracut` |
| Kernel image | `/boot/vmlinuz-*` | `/boot/vmlinuz-*` |
| Module dir | `/lib/modules/*` | `/lib/modules/*` |

## Exercises

**Beginner.** Print the running kernel release and the matching module directory.

**Intermediate.** List the filesystem modules available and one currently loaded.

**Challenge.** A server was moved to a new RAID controller and now fails with "unable to mount root". Write the diagnosis and the fix, and explain why the fix must happen on the initramfs rather than the kernel.

## Knowledge check

1. What does the kernel run first from the initramfs?
2. Why does an initramfs exist?
3. Where do modules live?
4. What fails if a storage driver is missing from the initramfs?
5. When must you regenerate the initramfs?

## Summary and further reading

The kernel needs an initramfs to reach the real root. Modules must match the running kernel, and most boot failures of this kind are archive contents, not kernel bugs.

- `man 7 boot`, `man 8 update-initramfs`, `man 8 dracut`
- `man 4 initrd`

## Navigation

Previous: [Bootloaders and GRUB](02-bootloader-and-grub.md)
Next: [systemd as PID 1](04-systemd-as-pid-1.md)
Module: [Module 06 overview](README.md)
