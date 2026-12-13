---
title: Firmware, UEFI and POST
module: 06
lesson: 01
difficulty: beginner
time: 20 minutes
prerequisites: [05-10]
---

# Firmware, UEFI and POST

| | |
|---|---|
| Difficulty | Beginner |
| Estimated time | 20 minutes |
| Prerequisites | Module 05 |

## What you will be able to do

- Describe what happens between power-on and the kernel starting.
- Explain the difference between BIOS and UEFI, and why it matters.
- State where the bootloader lives on each scheme.
- Read the kernel command line and know who sets it.

## Why it matters

A server that will not boot is a different problem depending on where it stopped: firmware, bootloader, kernel or userspace. The first question in any boot incident is "how far did it get", and the answer depends on this chain.

Secure Boot also lives here: it decides whether the bootloader and kernel are allowed to run at all.

## In plain language

The firmware is the first program that runs. It tests the hardware, finds something bootable, and hands control to it.

Under UEFI that something is a file on an EFI System Partition; under BIOS it was the first sector of a disk.

## Technically

1. Power on: the CPU starts executing firmware from flash.
2. POST: memory and devices are initialised and tested.
3. Boot device selection: UEFI reads boot entries from NVRAM (`efibootmgr` shows them); BIOS reads the MBR.
4. UEFI loads an EFI application such as `grubx64.efi` or `systemd-bootx64.efi` from the ESP; BIOS loads the MBR boot code.
5. Control passes to the bootloader, which loads the kernel and initramfs.

Secure Boot verifies signatures along that path against keys in firmware. A self-compiled kernel without an enrolled key will not boot with Secure Boot enabled.

## Diagram

```mermaid
flowchart TD
    P[Power on] --> F[Firmware POST]
    F --> S{Boot mode}
    S -->|UEFI| E["ESP: grubx64.efi"]
    S -->|BIOS| M[MBR boot code]
    E --> L[Bootloader]
    M --> L
    L --> K[Kernel and initramfs]
```

Firmware to bootloader to kernel; the middle step differs by mode.

## Commands

### UEFI or BIOS

```bash
[ -d /sys/firmware/efi ] && echo "UEFI" || echo "BIOS or not visible"
```

Line by line: the kernel exposes an EFI directory when it was booted under UEFI. Inside a container or WSL this is not meaningful; run it on the real host or VM.

### The kernel command line

```bash
cat /proc/cmdline
```

```text
initrd=\initrd.img WSL_ROOT_INIT=1 panic=-1 nr_cpus=22 hv_utils.timesync_implicit=1 printk.devkmsg=on console=hvc0 debug
```

Line by line: these are the parameters the bootloader passed to the kernel. `initrd=` names the initramfs, `panic=-1` means never reboot automatically on panic, `console=hvc0` selects the output device. On a normal server you would see `root=UUID=... ro quiet splash` or similar.

The command line is set in the bootloader configuration, not by the kernel itself.

## Files and configuration

| Path | Purpose |
|---|---|
| `/sys/firmware/efi` | Present when booted under UEFI |
| `/proc/cmdline` | Kernel parameters in effect |
| `/boot/efi` or `/efi` | EFI System Partition mount point |
| `/etc/default/grub` | GRUB defaults on Debian and RHEL |
| NVRAM entries | `efibootmgr -v` lists them |

## Guided walkthrough

1. Determine the boot mode on a machine you own.

   ```bash
   [ -d /sys/firmware/efi ] && echo UEFI || echo legacy
   ```

2. Read the parameters the kernel received.

   ```bash
   tr ' ' '\n' < /proc/cmdline | head -10
   ```

3. List UEFI boot entries, if applicable.

   ```bash
   sudo efibootmgr -v 2>/dev/null | head -5 || echo "not UEFI or no efibootmgr"
   ```

4. Compare with the firmware setup screen: note the boot order and whether Secure Boot is on.

## Common mistakes

### Assuming BIOS because the machine is old

Cause: old hardware can still be UEFI with CSM enabled.

Fix: check `/sys/firmware/efi`, which reflects how the kernel actually booted.

### Editing `/proc/cmdline`

Cause: it looks like a configuration file.

Fix: it is read-only kernel state; change `/etc/default/grub` and regenerate.

### Secure Boot blocks a custom kernel

Cause: the kernel is unsigned or the key is not enrolled.

Fix: enrol your key (MOK) or disable Secure Boot deliberately, and record the decision.

## Security notes

- Secure Boot is a defence against bootkits; disabling it lowers that barrier.
- Bootloader passwords (`grub` superuser) prevent editing kernel parameters at the console, which would otherwise grant root.
- The ESP is writable by root and is a persistence location; monitor it.
- Physical access usually defeats all of this; treat it as an assumption, not a control.

## Who uses this

- System administrators: boot troubleshooting and firmware updates.
- DevOps engineers: image building and Secure Boot in cloud images.
- Network engineers: appliance boot modes.
- Security practitioners: Secure Boot and boot-chain integrity.
- Support staff: "no bootable device" starts here.

## Debian and RHEL differences

| Item | Debian family | RHEL family |
|---|---|---|
| ESP mount | `/boot/efi` | `/boot/efi` |
| Bootloader default | GRUB | GRUB |
| `efibootmgr` package | `efibootmgr` | `efibootmgr` |
| Secure Boot tooling | `mokutil` | `mokutil`, `keytool` |

## Exercises

**Beginner.** Determine whether your lab VM boots under UEFI or BIOS and state the evidence.

**Intermediate.** Print your kernel command line and explain three parameters.

**Challenge.** Describe the sequence from power-on to a login prompt, naming the file that hands over to the kernel on both boot schemes.

## Knowledge check

1. What does POST do?
2. Where does UEFI look for the bootloader?
3. Where does BIOS look?
4. What does `initrd=` mean?
5. What does Secure Boot verify?

## Summary and further reading

Firmware runs POST, picks a boot device, and loads a bootloader; the bootloader loads kernel and initramfs with a command line. The boot mode decides where the bootloader lives.

- `man 7 boot`, `man 8 efibootmgr`
- `man 5 grub` on a GRUB system

## Navigation

Previous: [Module 05 overview](../05-permissions/README.md)
Next: [Bootloaders and GRUB](02-bootloader-and-grub.md)
Module: [Module 06 overview](README.md)
