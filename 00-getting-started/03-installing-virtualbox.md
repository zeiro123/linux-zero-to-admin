---
title: Installing VirtualBox
module: 00
lesson: 03
difficulty: beginner
time: 40 minutes
prerequisites: [00-02]
---

# Installing VirtualBox

| | |
|---|---|
| Difficulty | Beginner |
| Estimated time | 40 minutes |
| Prerequisites | Lesson 00.02 |

## What you will be able to do

- Install VirtualBox on Windows, macOS or Linux from the official package.
- Verify the installer before you run it.
- Create a host-only network so lab machines can talk to each other and nothing else.
- Confirm that hardware virtualisation is available to the hypervisor.
- Recover a virtual machine from a snapshot.

## Why it matters

A helpdesk engineer needs to reproduce a user's problem with a package upgrade. They cannot install packages on the user's laptop, and the test server is shared. With a hypervisor on their own machine they build a copy, reproduce the fault, test the fix, and hand over a verified answer in an hour instead of asking for a maintenance window.

## In plain language

A hypervisor is a program that pretends to be a computer. You give it a disk image and an installer, and it behaves like a machine you just unboxed: it can be switched on, broken and thrown away.

VirtualBox is the free, cross-platform one. It is not the fastest and not what runs a datacenter, but it is the easiest to learn on and it behaves the same on Windows, macOS and Linux.

## Technically

VirtualBox is a type 2 hypervisor: it runs as an application on your operating system and asks the CPU for hardware virtualisation extensions (Intel VT-x or AMD-V). Those extensions let guest code run directly on the processor for most instructions, which is why a virtual machine is fast rather than emulated instruction by instruction.

A virtual machine is described by a configuration file (`.vbox`) and one or more disk images (`.vdi`, `.vmdk`). The configuration holds memory, processor count, network adapters, storage controllers and snapshot metadata. The disk image holds the guest's blocks.

VirtualBox supports several network modes. **NAT** lets the guest reach the internet through the host, and blocks inbound connections. **Host-only** creates a private network between host and guests, invisible to the physical network. **Bridged** puts the guest directly on the physical network, which is what you want almost never in a lab.

## Diagram

```mermaid
flowchart LR
    HOST[Host operating system] --> VB[VirtualBox application]
    VB --> VM1[ubuntu-lab]
    VB --> VM2[rocky-lab]
    VM1 --> NAT1[NAT adapter: internet]
    VM1 --> HO1[Host-only adapter: private lab network]
    VM2 --> NAT2[NAT adapter: internet]
    VM2 --> HO2[Host-only adapter: private lab network]
    HO1 --- SW[Host-only network]
    HO2 --- SW
```

Each guest has two adapters: NAT for downloads, and a host-only adapter on a private network shared only with your other lab machines.

## Commands

### VBoxManage

Purpose: control VirtualBox from the command line, including when the graphical interface is unavailable.

Syntax: `VBoxManage <subcommand> [options]`

| Subcommand | Purpose |
|---|---|
| `--version` | Print the installed version |
| `list vms` | List registered machines |
| `list hostonlyifs` | List host-only network interfaces |
| `hostonlyif create` | Create a host-only interface |
| `snapshot <vm> take <name>` | Take a snapshot of a machine |
| `snapshot <vm> restore <name>` | Restore a machine to a snapshot |

```bash
VBoxManage --version
```

Expected result: a single version string such as `7.1.6r167084`, with no other text. If the shell reports `command not found`, the binary is not on your `PATH`: on Windows it lives under `C:\Program Files\Oracle\VirtualBox\`, on macOS under `/Applications/VirtualBox.app/Contents/MacOS/`, and on Linux in `/usr/bin/` when installed from the distribution package.

No output block is shown for these commands because VirtualBox is not installed in the environment where this lesson was written. The lesson states what each command does and what success looks like; the screenshots and a captured session are listed in `MAINTAINERS/MISSING-SCREENSHOTS.md` and will be added from a real installation.

### Creating the host-only network

The graphical interface can do this, but the command is quicker and scriptable. Run it once, as your normal user.

```bash
VBoxManage hostonlyif create
```

The command prints the name of the interface it created, for example `Interface 'vboxnet0' was successfully created`. Then configure its address:

```bash
VBoxManage hostonlyif ipconfig vboxnet0 --ip 192.168.56.1 --netmask 255.255.255.0
```

| Part | Meaning |
|---|---|
| `vboxnet0` | The interface name printed by the previous command |
| `--ip` | The host's address on this private network |
| `--netmask` | The network size; 24 bits is the usual lab choice |

The address range 192.168.56.0/24 is VirtualBox's own default for host-only networks and does not conflict with typical home networks. If your home network already uses it, choose another private range such as 192.168.57.0/24.

## Files and configuration

| Path | Purpose |
|---|---|
| `~/.config/VirtualBox/VirtualBox.xml` | Global settings: machine list, host-only networks, defaults |
| `~/VirtualBox VMs/<name>/<name>.vbox` | One machine's configuration, including snapshots |
| `~/VirtualBox VMs/<name>/<name>.vdi` | The virtual disk |
| `/etc/vbox/networks.conf` | Allowed host-only ranges on Linux, when restricted |

Field by field, for the machine configuration you will edit most often through the interface:

| Setting | Meaning | Sensible lab value |
|---|---|---|
| Memory size | RAM given to the guest | 4 GB for a server guest |
| Processor count | Virtual CPUs | 2 |
| EFI | Whether the guest boots in UEFI mode | Enabled for Rocky 10 and Ubuntu 26.04 |
| Storage controller | Which virtual controller the disk is attached to | SATA or NVMe |
| Adapter 1 | Network mode and network | NAT |
| Adapter 2 | Second network | Host-only, `vboxnet0` |
| Shared folders | Host directories exposed to the guest | None during the course |

## Guided walkthrough

1. Check that hardware virtualisation is enabled. On Windows, Task Manager, Performance, CPU shows "Virtualisation: Enabled". On Linux, `grep -c vmx /proc/cpuinfo` (Intel) or `grep -c svm /proc/cpuinfo` (AMD) returns a number greater than zero.
2. Download the installer for your platform from <https://www.virtualbox.org/wiki/Downloads>. Download the matching Extension Pack only if you need USB 2.0/3.0 or remote display support.
3. Find the published checksum on the same page and compare it with the file you downloaded. Lesson 00.04 shows the exact command on Linux and macOS; on Windows, `certutil -hashfile <file> SHA256` prints the same value.
4. Install with the defaults, accepting the network driver prompts. On Linux, install the kernel modules package for your distribution so the host modules rebuild after kernel updates.
5. Start VirtualBox. The Manager window opens with an empty machine list.
6. Create the host-only network, either in File, Tools, Network Manager, or with the two `VBoxManage` commands above.
7. Open Preferences, General, and set the default machine folder to a disk with at least 60 GB free.
8. Close VirtualBox. Nothing has been installed in a guest yet; that is lesson 00.04.

## Common mistakes

### `VT-x is not available (VERR_VMX_NO_VMX)`

Cause: virtualisation is disabled in firmware, or another hypervisor has claimed the extensions.

Fix: enable Intel VT-x or AMD-V in firmware settings. On Windows, if Hyper-V, WSL2, Memory Integrity or the Windows hypervisor platform is active, VirtualBox uses the Windows hypervisor rather than raw extensions; it works, but nested guests and some features behave differently. Close other hypervisors, or accept the slower path.

### The guest boots to `FATAL: No bootable medium found`

Cause: the installer image is not attached, or the boot order puts the empty disk first.

Fix: open Settings, Storage, and attach the ISO to the optical drive. Confirm the ISO is attached, not merely listed in the media registry.

### Shared folders are not visible in the guest

Cause: guest additions are not installed, or the user is not in the `vboxsf` group.

Fix: install guest additions inside the guest, add the user to `vboxsf`, then log out and back in. For this course, prefer copying files with `scp`; it teaches a skill you will use on real servers.

## Security notes

- Download only from virtualbox.org. Third-party mirrors bundle adware and, occasionally, worse.
- Verify the checksum before installing. A hypervisor runs with high privilege on your host.
- Read the Extension Pack licence before installing it. Its terms differ from the base product's, and commercial use has conditions.
- Do not bridged-network a lab machine with a default password. NAT plus host-only is the safe default.
- Keep the hypervisor updated: its network stack and shared-folder code have had security fixes.

## Who uses this

- System administrators: reproduce a fault without touching production.
- DevOps engineers: local testing before pushing a change to a pipeline.
- Network engineers: pair VirtualBox with GNS3 for routed labs.
- Security practitioners: an isolated range for authorised testing only.
- Support staff: build a copy of the user's environment to test a fix.

## Debian and RHEL differences

| Task | Debian family | RHEL family |
|---|---|---|
| Install from vendor repository | Add Oracle's apt repository, then `apt install virtualbox-7.1` | Add Oracle's dnf repository, then `dnf install VirtualBox-7.1` |
| Kernel modules | `virtualbox-dkms` and headers | `kmod-VirtualBox` or DKMS build |
| Build prerequisites | `build-essential`, `linux-headers-$(uname -r)` | `gcc`, `make`, `kernel-devel`, `kernel-headers` |

Package names change with releases. If a name is rejected, search the repository with `apt search virtualbox` or `dnf search virtualbox` and read the descriptions.

## Exercises

**Beginner.** Install VirtualBox, create the host-only network, and record the interface name and address the tool reported.

**Intermediate.** Find the checksum published on the download page and verify your installer. Record both values in your lab notes.

**Challenge.** Deliberately detach the ISO from a machine you have already installed and start it. Record the exact error, then reattach the ISO and confirm the machine boots again.

## Knowledge check

1. What does a type 2 hypervisor rely on from the CPU?
2. Why is host-only networking safer than bridged for a lab?
3. Where does VirtualBox store a machine's configuration and snapshots?
4. What does `VBoxManage hostonlyif ipconfig` change?
5. Why should you verify an installer checksum before running it?

## Summary and further reading

VirtualBox gives you disposable computers on your own machine. Install it from the vendor, verify what you downloaded, create one host-only network for lab traffic, and keep NAT for downloads. Every lesson that changes storage, boot or networking assumes you can snapshot and restore.

- VirtualBox downloads: <https://www.virtualbox.org/wiki/Downloads>
- VirtualBox manual, networking: <https://www.virtualbox.org/manual/ch06.html>
- VirtualBox manual, snapshots: <https://www.virtualbox.org/manual/ch01.html#snapshots>

## Navigation

Previous: [What a lab is and why you need one](02-what-a-lab-is-and-why-you-need-one.md)
Next: [Installing Ubuntu Server](04-installing-ubuntu-server.md)
Module: [Module 00 overview](README.md)
