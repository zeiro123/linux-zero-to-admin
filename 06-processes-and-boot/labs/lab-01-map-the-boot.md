# Lab 01: Map your own boot

| | |
|---|---|
| Module | 06 |
| Time | 30 minutes |
| Environment | Your own lab VM, booted normally |

## Goal

Produce a one-page map of how this specific machine boots, with evidence for each stage.

## Scenario

You have inherited a server and must document its boot chain before changing anything. No assumptions: every statement must be backed by a command you ran.

## Tasks

1. Record the boot mode: UEFI or legacy.
2. Record the kernel release, its command line, and the initramfs filename.
3. Identify PID 1 and the default target.
4. List the five slowest units at boot and the total boot time.
5. State which storage module the root filesystem needs, if it is a module at all.

## Hints

<details>
<summary>Hint 1</summary>

`[ -d /sys/firmware/efi ]` tells you the mode; `/proc/cmdline` gives the parameters.

</details>

<details>
<summary>Hint 2</summary>

`systemd-analyze`, `systemd-analyze blame` and `systemctl get-default` cover the systemd half.

</details>

<details>
<summary>Hint 3</summary>

`findmnt /` shows the root device, and `lsmod` shows whether its driver is built in or loaded.

</details>

## Verification

Your map should contain, with a command or file for each:

- boot mode and the evidence
- kernel release and command line
- initramfs path
- PID 1 command
- default target
- total boot time and three slowest units

## Solution

A valid answer looks like this in shape, with your own values:

| Stage | Finding | Evidence |
|---|---|---|
| Firmware | UEFI | `/sys/firmware/efi` exists |
| Kernel | 6.x.y | `uname -r` |
| Command line | root=UUID..., ro | `/proc/cmdline` |
| Initramfs | /boot/initrd.img-6.x.y | cmdline and `ls /boot` |
| PID 1 | systemd | `ps -p 1 -o comm=` |
| Target | multi-user.target | `systemctl get-default` |

## Cleanup

None. Do not change anything in this lab.
