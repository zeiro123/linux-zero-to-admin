---
title: What an operating system does
module: 01
lesson: 01
difficulty: beginner
time: 25 minutes
prerequisites: [00-10]
---

# What an operating system does

| | |
|---|---|
| Difficulty | Beginner |
| Estimated time | 25 minutes |
| Prerequisites | Module 00 |

## What you will be able to do

- Describe the jobs an operating system performs, in the order they matter to an administrator.
- Explain the kernel boundary and why it exists.
- Read `uname` and `/proc/version` and say what each field means.
- Recognise which layer a problem belongs to before you start fixing it.

## Why it matters

A support ticket says "the server is slow". The queue could be a database, a full disk, a runaway process, a broken driver or a failing disk. An administrator who understands the layers asks six questions in the right order and finds the answer in minutes. One who does not restarts the service and waits for it to happen again.

The layers also tell you what you can change safely. A configuration file is yours. A kernel parameter is yours with care. A driver bug is not something you patch at 2 a.m.

## In plain language

An operating system is the manager of a building. It does not do the work itself; it decides who gets the lift, which room is free, when the heating runs, and who is allowed through which door.

Programs are the tenants. They ask the manager for things rather than taking them: a room, a key, some power. The manager keeps the accounts and enforces the rules.

## Technically

An operating system has five jobs, and each has a corresponding part of Linux:

| Job | What it means | Where it lives in Linux |
|---|---|---|
| Hardware abstraction | Present disks, network cards and devices as uniform interfaces | Kernel drivers, `/dev`, `/sys` |
| Scheduling | Decide which process runs on which CPU and for how long | Kernel scheduler, visible in `ps` and `top` |
| Memory management | Give each process its own address space, move pages to disk when needed | Kernel, visible in `free` and `/proc/meminfo` |
| Storage | Organise blocks into files and directories, enforce permissions | Filesystem drivers, VFS, visible in `df` and `mount` |
| Protection | Separate users, enforce permissions, mediate privileged operations | Kernel with `uid`/`gid`, syscalls, capabilities |

Programs reach the kernel through **system calls**: `open`, `read`, `write`, `fork`, `execve`, and several hundred others. A system call is a controlled crossing into privileged code. Everything a program can do to the machine passes through one, which is why the boundary is where security controls live.

The kernel runs in privileged CPU mode; ordinary programs run in unprivileged mode. That distinction is enforced by the processor, not by politeness.

## Diagram

```mermaid
flowchart TD
    U[Applications and shell] -->|system calls| K[Kernel]
    K --> S[Scheduler]
    K --> M[Memory manager]
    K --> F[Filesystems and VFS]
    K --> D[Device drivers]
    K --> N[Network stack]
    S --> H[Hardware]
    M --> H
    F --> H
    D --> H
    N --> H
```

Applications never touch hardware directly. Every request crosses the system call boundary into the kernel, which then talks to the hardware.

## Commands

### uname

Purpose: report kernel and machine identity.

```bash
uname -a
```

Output from the lab system:

```text
Linux tchimber-msa-lp 6.18.58.1-microsoft-standard-WSL2 #1 SMP PREEMPT_DYNAMIC Tue Oct 27 00:24:11 UTC 2026 x86_64 GNU/Linux
```

Line by line, field by field:

| Field | Value here | Meaning |
|---|---|---|
| Kernel name | `Linux` | Which operating system kernel |
| Hostname | `tchimber-msa-lp` | The machine's name |
| Kernel release | `6.18.58.1-microsoft-standard-WSL2` | Version and build identity |
| Build string | `#1 SMP PREEMPT_DYNAMIC ...` | Build number, SMP support, preemption model, build date |
| Architecture | `x86_64` | 64-bit Intel-compatible |
| Operating system | `GNU/Linux` | Kernel plus GNU userspace |

On a normal server the release looks like `6.8.0-31-generic` on Ubuntu or `5.14.0-427.el9.x86_64` on a RHEL-family system. The `-generic` and `el9` suffixes belong to the distribution's packaging, not to the kernel project.

### /proc/version

Purpose: the same information as the kernel itself reports it, in a single line.

```bash
cat /proc/version
```

```text
Linux version 6.18.58.1-microsoft-standard-WSL2 (root@6869314ecc53) (gcc (GCC) 13.2.0, GNU ld (GNU Binutils) 2.41) #1 SMP PREEMPT_DYNAMIC Tue Oct 27 00:24:11 UTC 2026
```

Line by line: version, then the user and host that compiled it, then the compiler and linker versions, then the build flags and date. `/proc` is not a directory on disk; it is a view the kernel generates on demand. Reading a file there is a system call into the kernel, which is why the numbers are always current.

### free and nproc

Purpose: see two of the kernel's management jobs directly.

```bash
free -h
nproc
```

The output of `free` is explained in lesson 00.02; `nproc` prints the number of logical processors the scheduler can use. If `nproc` says 2 and the machine is slow, the question is what those two processors are doing, not how many there are.

## Files and configuration

| Path | Purpose |
|---|---|
| `/proc/` | Kernel-generated view of processes, memory and settings |
| `/sys/` | Kernel-generated view of devices and drivers |
| `/dev/` | Device nodes: block devices, character devices, terminals |
| `/etc/` | Configuration, read by programs, not by the kernel |
| `/boot/` | Kernel images, initramfs, bootloader configuration |

| File | What it tells you |
|---|---|
| `/proc/cmdline` | Kernel command line used at boot |
| `/proc/meminfo` | Memory counters, the source `free` reads |
| `/proc/cpuinfo` | Per-processor details |
| `/proc/sys/` | Tunable kernel parameters, written by `sysctl` |

## Guided walkthrough

1. Print the machine identity.

   ```bash
   uname -a
   ```

2. Print the kernel's own build string and compare.

   ```bash
   cat /proc/version
   ```

3. See the kernel command line this machine booted with.

   ```bash
   cat /proc/cmdline
   ```

4. Count processors and check memory.

   ```bash
   nproc
   free -h
   ```

5. List a kernel-managed directory and notice it has no real files on disk.

   ```bash
   ls /sys/class/net
   ```

   Each entry is a network interface the kernel knows about. Nothing is stored; the kernel generates the listing.

## Common mistakes

### Treating `/proc` as a normal directory

Cause: `ls /proc` looks like a directory of files, so people copy from it, back it up or try to edit entries.

Fix: read it, do not store it. Changes are made through `sysctl` or files under `/proc/sys`, and many entries are read-only by design.

### Changing kernel parameters to fix an application problem

Cause: a search result suggests `vm.swappiness=10` for a slow application.

Fix: measure first. Most application slowness is not a kernel tunable; module 16 teaches the measurement order. Record any change and why it was made.

### Looking for configuration in the kernel

Cause: assuming `uname` output or `/proc` holds service settings.

Fix: service configuration lives in `/etc`. The kernel knows nothing about nginx.

## Security notes

- The kernel boundary is the primary security boundary on a Linux host. Controls such as SELinux and AppArmor hook into it; disabling them removes enforcement, not just noise.
- Kernel parameters can weaken protections: `kernel.dmesg_restrict=0` exposes kernel messages, `vm.mmap_min_addr=0` removes a mitigation. Module 13 covers these.
- Loading a kernel module adds privileged code to the running kernel. Only load signed modules from trusted packages.
- `/proc/<pid>/` is readable by the process owner and by root; it exposes command lines, environment and file descriptors, which can include secrets.

## Who uses this

- System administrators: decide whether a fault belongs to the application, the service manager, the filesystem or the kernel.
- DevOps engineers: container limits are kernel features (namespaces, cgroups) exposed through an orchestrator.
- Network engineers: the network stack is the kernel, which is why some tuning lives in `sysctl`, not in a daemon.
- Security practitioners: every control ultimately enforces a decision made at the system call boundary.
- Support staff: a useful first question is which layer the symptom belongs to.

## Debian and RHEL differences

| Task | Debian family | RHEL family |
|---|---|---|
| Kernel package name | `linux-image-<version>` | `kernel` |
| Kernel release suffix | `-generic` or a cloud suffix | `.el10`, distribution-tagged |
| Extra modules | `linux-modules-extra-<version>` | `kernel-modules-extra` |
| Kernel parameters | `/etc/sysctl.d/*.conf` | `/etc/sysctl.d/*.conf` |

## Exercises

**Beginner.** Run `uname -a`, `cat /proc/version` and `cat /proc/cmdline`. Write down the kernel release and one boot parameter you can identify.

**Intermediate.** Find the kernel's view of your network interfaces and of your memory. Which file in `/proc` would you read to see the number of processes currently running?

**Challenge.** A service is slow and the disk is 95 percent full. Using the five jobs of an operating system, list the layers you would check in order back to front, and say what evidence would rule each one out.

## Knowledge check

1. Name the five jobs of an operating system.
2. What is a system call, and why does the kernel boundary matter for security?
3. What does each field of `uname -a` tell you?
4. Why is `/proc` not a directory on disk?
5. Where does service configuration live, and why is that not the kernel?

## Summary and further reading

An operating system abstracts hardware, schedules work, manages memory, organises storage and enforces protection. Linux does this with a kernel that applications reach only through system calls. Understanding which layer a symptom belongs to is the difference between a fix and a restart.

- Linux kernel documentation: <https://docs.kernel.org/>
- `man 2 syscalls` on a Linux system lists the available calls
- proc(5) manual page: <https://man7.org/linux/man-pages/man5/proc.5.html>

## Navigation

Previous: [Module 00 overview](../00-getting-started/README.md)
Next: [Unix, GNU and Linux history](02-unix-gnu-and-linux-history.md)
Module: [Module 01 overview](README.md)
