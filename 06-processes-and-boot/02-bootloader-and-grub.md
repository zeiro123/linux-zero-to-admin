---
title: Bootloaders and GRUB
module: 06
lesson: 02
difficulty: intermediate
time: 25 minutes
prerequisites: [06-01]
---

# Bootloaders and GRUB

| | |
|---|---|
| Difficulty | Intermediate |
| Estimated time | 25 minutes |
| Prerequisites | Lesson 06.01 |

## What you will be able to do

- Explain what GRUB does and where its configuration comes from.
- Read `/etc/default/grub` and know which changes need regeneration.
- Reset a forgotten root password through the GRUB menu on your own system.
- Protect the bootloader so that is not possible for others.

## Why it matters

The bootloader is the layer where a misconfiguration turns into an unbootable machine, and where an attacker with console access turns into root in two minutes. Both the recovery and the hardening live in the same place.

## In plain language

GRUB is a small program that shows a menu, loads the kernel, and can pass it instructions. Its real configuration is generated from a few files you edit.

## Technically

GRUB reads `grub.cfg`, a generated file. On Debian and Ubuntu you edit `/etc/default/grub` and `/etc/grub.d/*`, then run `update-grub`. On RHEL you edit `/etc/default/grub` and run `grub2-mkconfig -o /boot/grub2/grub.cfg` (or `/boot/efi/EFI/<distro>/grub.cfg` on UEFI).

Do not edit `grub.cfg` by hand: the next regeneration overwrites it.

`GRUB_TIMEOUT`, `GRUB_CMDLINE_LINUX`, `GRUB_CMDLINE_LINUX_DEFAULT` and `GRUB_DEFAULT` are the settings that matter most in practice.

## Diagram

```mermaid
flowchart LR
    D["/etc/default/grub"] --> G[update-grub or grub2-mkconfig]
    T["/etc/grub.d/*"] --> G
    G --> C[grub.cfg generated]
    C --> B[Bootloader reads it]
```

You edit the sources; the generator writes what the bootloader reads.

## Commands

### Inspecting

```bash
cat /etc/default/grub 2>/dev/null | grep -v '^#' | head -8
```

Line by line: the uncommented settings. `GRUB_CMDLINE_LINUX_DEFAULT` is what the distribution adds by default, usually `quiet splash`; `GRUB_CMDLINE_LINUX` is appended always.

### The effective parameters

```bash
tr ' ' '\n' < /proc/cmdline | head -8
```

Line by line: what the kernel actually received, which is the only authoritative answer. If your edit is not here, the regeneration did not happen or the wrong file was edited.

## Files and configuration

| Path | Role |
|---|---|
| `/etc/default/grub` | Main editable settings |
| `/etc/grub.d/` | Scripts that generate menu entries |
| `/boot/grub/grub.cfg` | Debian generated file |
| `/boot/grub2/grub.cfg` | RHEL generated file, legacy BIOS |
| `/boot/efi/EFI/<distro>/grub.cfg` | RHEL UEFI |
| `/etc/grub.d/40_custom` | Custom menu entries, preserved |

## Guided walkthrough

1. Read the current defaults.

   ```bash
   grep -E '^GRUB_(DEFAULT|TIMEOUT|CMDLINE)' /etc/default/grub
   ```

2. Change the timeout to 10 seconds, in a lab VM.

   ```bash
   sudo sed -i 's/^GRUB_TIMEOUT=.*/GRUB_TIMEOUT=10/' /etc/default/grub
   sudo update-grub
   ```

3. Confirm the generated file changed.

   ```bash
   grep -n 'set timeout' /boot/grub/grub.cfg | head -3
   ```

4. Add a harmless parameter and verify after reboot.

   ```bash
   sudo sed -i 's/^GRUB_CMDLINE_LINUX=.*/GRUB_CMDLINE_LINUX="console=tty0"/' /etc/default/grub
   sudo update-grub
   ```

5. Root password recovery, in your own lab VM only: at the GRUB menu press `e`, append `rw init=/bin/bash` to the `linux` line, boot with Ctrl-X, then `passwd root`, then `exec /sbin/init` or reboot.

## Common mistakes

### Edited `grub.cfg` and nothing persisted

Cause: the file is generated.

Fix: edit `/etc/default/grub` and regenerate.

### `update-grub: command not found` on RHEL

Cause: the Debian wrapper does not exist there.

Fix: `grub2-mkconfig -o /boot/grub2/grub.cfg` and `grub2-install` where needed.

### Machine unbootable after a kernel update

Cause: the initramfs or menu entry was not regenerated, or the ESP filled up.

Fix: boot an older kernel from the menu, then regenerate; check free space on `/boot`.

## Security notes

- Anyone with console access can add `init=/bin/bash` and become root; set a GRUB password (`set superuser` in `/etc/grub.d/40_custom`) to stop it.
- Keep physical and console access controlled; this is a control that depends on it.
- Secure Boot plus a bootloader password is the practical baseline.
- Every recovery technique in this lesson is also an attack technique. Use it only on systems you own or are authorised to recover.

## Who uses this

- System administrators: kernel parameters, recovery, boot menus.
- DevOps engineers: cloud images and serial console parameters.
- Network engineers: appliance boot menus.
- Security practitioners: console access is a standard escalation path.
- Support staff: "it drops to a grub prompt" is this lesson.

## Debian and RHEL differences

| Item | Debian family | RHEL family |
|---|---|---|
| Regenerate | `update-grub` | `grub2-mkconfig -o ...` |
| Config path | `/boot/grub/grub.cfg` | `/boot/grub2/grub.cfg` |
| Install to disk | `grub-install` | `grub2-install` |
| Default file | same | same |

## Exercises

**Beginner.** List the settings in `/etc/default/grub` that affect the menu timeout and the kernel command line.

**Intermediate.** Change the default kernel parameters in a lab VM, regenerate, reboot, and prove the change.

**Challenge.** Write the steps to recover a root password on a VM you own, then the same steps with a GRUB password set, and explain the difference in outcome.

## Knowledge check

1. What generates `grub.cfg`?
2. Which file should you edit on Debian?
3. Which command regenerates on RHEL?
4. What does `init=/bin/bash` achieve?
5. How do you prevent it?

## Summary and further reading

GRUB reads a generated file; you edit `/etc/default/grub` and regenerate. That file also controls whether console access can become root.

- `man 5 grub`, `man 8 update-grub` (Debian), `man 8 grub2-mkconfig` (RHEL)
- GNU GRUB manual: <https://www.gnu.org/software/grub/manual/grub/>

## Navigation

Previous: [Firmware, UEFI and POST](01-firmware-uefi-and-post.md)
Next: [The kernel and initramfs](03-kernel-and-initramfs.md)
Module: [Module 06 overview](README.md)
