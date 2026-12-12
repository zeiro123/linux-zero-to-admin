---
title: What a lab is and why you need one
module: 00
lesson: 02
difficulty: beginner
time: 25 minutes
prerequisites: [00-01]
---

# What a lab is and why you need one

| | |
|---|---|
| Difficulty | Beginner |
| Estimated time | 25 minutes |
| Prerequisites | Lesson 00.01 |

## What you will be able to do

- Explain the difference between a lab machine and a machine that matters.
- Describe what a virtual machine is and what a hypervisor does.
- Decide whether a task needs a virtual machine, a container or a cloud instance.
- Measure your host's capacity before you commit to a lab design.
- Explain why a snapshot is not a backup.

## Why it matters

A junior administrator is asked to add a disk to a server. They read that `fdisk` can do it, run it on the wrong disk, and destroy the partition table of the running system. The task was routine. The difference between a story and an incident was whether the command ran against something disposable.

Every exercise in this course touches real commands that can delete data, break boot or cut off network access. The lab exists so that mistakes are free.

## In plain language

A chef learning a new knife technique practises on vegetables, not on the customer's dinner. A driving student practises in a dual-control car on a quiet road, not in traffic on the motorway.

Your lab is the dual-control car. You can stall it, scrape it and restart it, and nobody is harmed. When you are confident, you use the same skills on the real thing.

## Technically

A **virtual machine** (VM) is a complete computer emulated in software: its own kernel, its own disks, its own network interfaces, its own boot process. The software that runs it is a **hypervisor**. A **type 2 hypervisor** runs as an application on your operating system, which is what VirtualBox and VMware Workstation are. A **type 1 hypervisor** runs directly on the hardware, which is what KVM, Xen, Hyper-V and ESXi are.

A **container** is not a virtual machine. It is one or more processes on the host kernel, isolated with kernel features: namespaces for what the process can see, and control groups for what it can use. There is no second kernel, no boot, no virtual disk controller. That makes containers fast and small, and it also means they cannot honestly demonstrate boot, kernel modules, block devices, LVM, RAID or real network interfaces.

A **snapshot** records the state of a virtual disk at a moment in time. Restoring it discards everything written since. It is an undo button, not a backup: it lives on the same disk as the machine, so losing the disk loses both. Lesson 03.03 covers real backups.

**Blast radius** is the set of things a mistake can damage. A lab machine has a blast radius of one. A shared test server has a blast radius of a team. A production server has a blast radius of a company.

## Diagram

```mermaid
flowchart TD
    H[Your computer] --> HY[Hypervisor]
    HY --> V1[Ubuntu VM]
    HY --> V2[Rocky VM]
    V1 --> K1[Own kernel and disks]
    V2 --> K2[Own kernel and disks]
    H --> C[Container engine]
    C --> P1[Process with namespaces]
    C --> P2[Process with namespaces]
    P1 --> SK[Shared host kernel]
    P2 --> SK
```

The diagram shows the structural difference: each virtual machine has its own kernel and its own devices, while containers share the host kernel and see only what their namespaces expose.

## Commands

### systemd-detect-virt

Purpose: report whether the system is running virtualised, and by what.

Syntax: `systemd-detect-virt [options]`

| Part | Meaning |
|---|---|
| `systemd-detect-virt` | Prints a short identifier for the virtualisation technology |
| `--vm` | Exit successfully only if running in a virtual machine |
| `--container` | Exit successfully only if running in a container |

Output from the lab environment used to write this lesson:

```text
wsl
```

Line by line: a single word, the technology detected. `wsl` means Windows Subsystem for Linux, which is a virtual machine with a Microsoft kernel. On physical hardware the command prints `none`. Inside a container on this host it printed `wsl`, because the container shares the host kernel and the tool reported the outer virtual machine rather than the container: detection names one layer, not the whole stack. The exit status is what matters in scripts: `0` means detected, `1` means not detected.

### uname

Purpose: print kernel and system information.

Syntax: `uname [options]`

| Option | Effect |
|---|---|
| `-r` | Kernel release |
| `-a` | Everything: kernel name, hostname, release, version, machine, operating system |
| `-m` | Hardware architecture |

```bash
uname -r
```

```text
6.18.58.1-microsoft-standard-WSL2
```

Line by line: `6.18.58.1` is the kernel version. `microsoft-standard-WSL2` says who built it and for what. On an Ubuntu virtual machine you would see something like `6.8.0-31-generic`; on Rocky, an `el10` suffix. The version tells you which kernel features and fixes are present.

### free

Purpose: show memory and swap use.

```bash
free -h
```

```text
               total        used        free      shared  buff/cache   available
Mem:           7.5Gi       1.1Gi       4.8Gi        27Mi       1.8Gi       6.4Gi
Swap:          2.0Gi          0B       2.0Gi
```

Line by line: `total` is the memory the kernel can address. `used` includes what applications hold. `free` is memory doing nothing, which is not the number to watch. `buff/cache` is memory holding file data, reclaimable on demand. `available` is the realistic figure for "can I start another process". A machine with 200 MB `free` and 6 GB `available` is healthy.

### df

Purpose: show filesystem capacity and use.

```bash
df -h /
```

```text
Filesystem      Size  Used Avail Use% Mounted on
/dev/sdf       1007G  1.6G  955G   1% /
```

Line by line: `/dev/sdf` is the device holding the root filesystem. `Size` is the filesystem's total, `Avail` what a normal user can still write. `Use%` is the number that triggers alerts. `Mounted on` shows the path this filesystem serves. On a virtual machine your device name will be `sda` or `vda`, not `sdf`.

### nproc

Purpose: report how many processors are available to this system.

```bash
nproc
```

```text
22
```

Line by line: the count of logical CPUs, including hyperthreads. Give a virtual machine two or four of them; the host still needs capacity for its own work.

## Files and configuration

| Path | Purpose |
|---|---|
| `/etc/os-release` | Distribution identity: name, version, codename |
| `/proc/cpuinfo` | Per-processor detail reported by the kernel |
| `/proc/meminfo` | Memory counters in kilobytes |
| `/sys/class/dmi/id/product_name` | Hardware or hypervisor product name |
| `labs-environment/README.md` | The three lab options in this repository |

The file `/etc/os-release` is the reliable way to identify a distribution; `lsb_release` depends on an extra package and is absent from minimal installs.

## Guided walkthrough

Nothing here changes your system permanently.

1. Find out what you are running on.

   ```bash
   systemd-detect-virt
   ```

   Expect `none` on physical hardware, or a technology name such as `kvm`, `oracle` or `wsl`.

2. Read the distribution identity.

   ```bash
   cat /etc/os-release
   ```

   `PRETTY_NAME` is the human-readable name; `VERSION_ID` is the machine-readable version.

3. Check memory.

   ```bash
   free -h
   ```

4. Check disk space on the root filesystem.

   ```bash
   df -h /
   ```

5. Check processor count.

   ```bash
   nproc
   ```

6. Decide your lab design and write it down before building anything: two virtual machines, 4 GB each, 25 GB disk each, host-only network, one snapshot after installation.

## Common mistakes

### Giving the virtual machine all of the host's memory

Cause: the host needs memory too, and once it starts swapping, the guest and the host both slow down.

Fix: leave at least 4 GB, or a quarter of total memory, for the host. A 16 GB machine runs two 4 GB guests comfortably.

### Using a bridged network adapter in a lab

Cause: bridging puts the guest on the physical network, where it can be reached by, and can reach, other machines you do not control.

Fix: use NAT for internet access and a host-only adapter for machine-to-machine traffic. Change to bridged only when a lesson needs it, and detach it afterwards.

### Treating a snapshot as a backup

Cause: both live on the same physical disk. A disk failure takes both.

Fix: use snapshots for undo, and copy backups off the machine. Module 08 and module 13 cover real backups.

## Security notes

- A lab machine with a bridged adapter and a default password is a target. Use host-only or NAT, and set a real password even in the lab.
- Download installers only from the vendor's own site, and check the published checksum. Lesson 00.04 shows how.
- Disable shared folders and shared clipboards unless a lesson needs them; they are a path between guest and host.
- If you use a cloud instance, assume it is internet-facing from the first second. Lesson 00.09 covers the controls.

## Who uses this

- System administrators: rebuild a broken service in a VM before touching production.
- DevOps engineers: the same idea at scale is an ephemeral environment per pull request.
- Network engineers: GNS3, EVE-NG and containerlab are the network equivalents of this lesson.
- Security practitioners: an isolated range is the only place to test a technique, with written authorisation.
- Support staff: reproduce a user's problem in a VM rather than experimenting on the user's machine.

## Debian and RHEL differences

| Task | Debian family | RHEL family |
|---|---|---|
| Distribution identity | `/etc/os-release` | `/etc/os-release`, plus `/etc/redhat-release` |
| Virtualisation detection | `systemd-detect-virt` | `systemd-detect-virt` |
| Guest agent | `qemu-guest-agent` package | `qemu-guest-agent` package |
| Default firewall | `ufw` if installed | `firewalld` enabled by default |

## Exercises

**Beginner.** Run the six commands in the walkthrough on your own machine and record the numbers. Compare memory to processor count: would two 4 GB virtual machines fit?

**Intermediate.** Identify the product name your system reports in `/sys/class/dmi/id/product_name`. What does it tell you about whether you are on hardware or in a hypervisor?

**Challenge.** Using only `free` and `df`, decide whether a machine with 8 GB RAM, 4 GB available and 3 GB disk free can host a 25 GB virtual machine. Explain which number made the decision.

## Knowledge check

1. What is the difference between a type 1 and a type 2 hypervisor?
2. Why can a container not demonstrate a boot process?
3. What does `available` mean in `free -h`, and why is it more useful than `free`?
4. Why is a snapshot not a backup?
5. What is blast radius, and how does a lab change it?

## Summary and further reading

A lab is a disposable system that makes mistakes cheap. Virtual machines give complete fidelity and cost disk and memory; containers are fast and honest only for userspace work. Measure the host before you build, use NAT and host-only networking, and snapshot before every destructive lesson.

- VirtualBox manual: <https://www.virtualbox.org/manual/>
- libvirt documentation: <https://libvirt.org/docs.html>
- Docker overview of containers and namespaces: <https://docs.docker.com/get-started/docker-overview/>

## Navigation

Previous: [How to use this repository](01-how-to-use-this-repository.md)
Next: [Installing VirtualBox](03-installing-virtualbox.md)
Module: [Module 00 overview](README.md)
