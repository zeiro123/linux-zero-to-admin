---
title: WSL as a quick lab
module: 00
lesson: 07
difficulty: beginner
time: 30 minutes
prerequisites: [00-02]
---

# WSL as a quick lab

| | |
|---|---|
| Difficulty | Beginner |
| Estimated time | 30 minutes |
| Prerequisites | Lesson 00.02 |

## What you will be able to do

- Install Windows Subsystem for Linux and explain what it actually is.
- Move between Windows and Linux paths without corrupting either.
- Enable systemd in a WSL distribution when a lesson needs services.
- Decide, before starting a lesson, whether WSL is sufficient or a virtual machine is required.

## Why it matters

Most administrators work on Windows laptops and administer Linux servers. Rebuilding a virtual machine to check one command is slow; waiting for a test server is slower. WSL gives a real Linux userspace with a real kernel, started in seconds, on the machine already in front of you.

The danger is using it for the wrong lessons. WSL has no bootloader of its own, no real disks, and a network stack that is not the one your servers use. Knowing the boundary is the skill.

## In plain language

WSL is a Linux flat built inside your Windows house. It has its own kitchen, but it shares the plumbing and the electricity. You can cook properly, but you cannot rewire the house from there.

For practising commands, editing files, running scripts and writing code, the flat is perfect. For learning how a server boots, how a disk is partitioned, or how a network interface is configured at the hardware level, you need the whole house: a virtual machine.

## Technically

WSL2 runs a real Linux kernel inside a lightweight virtual machine managed by Windows. Microsoft builds the kernel and updates it with Windows updates. Your distribution's userspace runs in that VM, so syscalls behave as they do on a server, unlike WSL1, which translated syscalls to Windows calls.

Consequences worth knowing before you rely on it:

| Area | WSL2 behaviour |
|---|---|
| Kernel | Microsoft-built, version string contains `microsoft-standard-WSL2` |
| Init | No systemd by default in older releases; current releases support enabling it |
| Disks | A virtual disk file, not physical devices; no partitioning practice |
| Network | NAT behind Windows, with a changing address unless configured |
| Files under `/mnt/c` | Served by a 9P filesystem, slow for many small files |
| SELinux | Not available; AppArmor behaviour differs from a server |

The performance point surprises people: a build in `/mnt/c/Users/...` can be ten times slower than the same build in the Linux home directory, because every file operation crosses the Windows boundary.

## Diagram

```mermaid
flowchart TD
    W[Windows] --> H[Hyper-V platform]
    H --> VM[Utility VM with Microsoft kernel]
    VM --> D1[Ubuntu userspace]
    VM --> D2[Other distributions]
    D1 --> MNT["/mnt/c: Windows files via 9P"]
    W --> EXE[wsl.exe controls distributions]
    EXE --> VM
```

One virtual machine hosts your distributions; `wsl.exe` on the Windows side is the control interface. Files under `/mnt/c` are not copied into Linux, they are served across a boundary.

## Commands

### wsl --install

Purpose: install WSL, the virtual machine platform, and a default distribution.

```powershell
wsl --install
```

Run in PowerShell or Windows Terminal as administrator. Expect a progress display, then a prompt to reboot. After the reboot, the distribution starts and asks for a UNIX username and password. That account is separate from your Windows account and is the one that gets `sudo`.

### wsl --status

Purpose: show the default distribution and the default WSL version.

```text
Default Distribution: Ubuntu
Default Version: 2
```

Line by line: the first line names the distribution started when you type `wsl`. The second shows the architecture version; `2` is the virtual machine implementation, which is what you want. If it says `1`, your syscalls are being translated, and lessons that depend on kernel behaviour will mislead you.

### wsl --list --verbose

Purpose: list installed distributions with their state and version.

```text
  NAME              STATE           VERSION
* Ubuntu            Running         2
  docker-desktop    Running         2
```

Line by line: `*` marks the default. `STATE` is `Running`, `Stopped` or `Installing`. `VERSION` is the WSL architecture. `docker-desktop` is a distribution installed by Docker Desktop for its own use; do not modify it.

### wsl --list --online

Purpose: list distributions available to install.

```powershell
wsl --list --online
```

Expect a table of names and friendly names, for example `Ubuntu`, `Ubuntu-24.04`, `Debian`, `kali-linux`. Install one by name:

```powershell
wsl --install -d Ubuntu
```

Use the names the command prints. They change as distributions are added and retired, which is why this lesson does not hard-code a list.

### uname

Purpose: show the kernel, which in WSL is the Microsoft kernel.

```bash
uname -r
```

```text
6.18.58.1-microsoft-standard-WSL2
```

Line by line: the version, then the build string that identifies it as Microsoft's WSL2 kernel. Compare with a server, where the string would be distribution-specific such as `6.8.0-31-generic` or `5.14.0-427.el9`. Any lesson about kernel modules, boot parameters or distribution kernels must be done elsewhere.

### wsl --shutdown

Purpose: stop all distributions and the utility virtual machine.

```powershell
wsl --shutdown
```

Use it after changing `/etc/wsl.conf` or `.wslconfig`, because those files are read at start. It is also the fix for a distribution that will not start.

### systemctl inside WSL

Purpose: manage services, once systemd is enabled.

Check whether systemd is running:

```bash
ps -p 1 -o comm=
```

If the output is `systemd`, services work as on a server. If it is `init` or a shell name, systemd is not enabled. Enable it by creating `/etc/wsl.conf` as root:

```ini
[boot]
systemd=true
```

Then shut WSL down from Windows and start the distribution again. Module 06 teaches systemd itself; this is only the switch.

## Files and configuration

| Path | Purpose |
|---|---|
| `/etc/wsl.conf` | Per-distribution settings: boot, interop, user, automount |
| `%UserProfile%\.wslconfig` | Global settings: memory, processors, swap for all distributions |
| `/mnt/c/` | Windows C: drive, served through 9P |
| `/etc/resolv.conf` | Generated by WSL unless you disable generation |

Field by field, for `/etc/wsl.conf`:

| Section | Field | Meaning |
|---|---|---|
| `[boot]` | `systemd=true` | Start systemd as PID 1 |
| `[automount]` | `enabled=true` | Mount Windows drives under `/mnt` |
| `[automount]` | `options="metadata"` | Preserve Linux permissions on Windows files, useful for Git |
| `[interop]` | `enabled=true` | Allow running Windows executables from Linux |
| `[user]` | `default=student` | Which user `wsl` starts as |

Field by field, for `.wslconfig`:

| Field | Meaning | Sensible value |
|---|---|---|
| `memory` | Maximum RAM for the utility VM | `8GB` on a 16 GB machine |
| `processors` | Maximum virtual CPUs | `4` |
| `swap` | Swap size | `2GB` |
| `localhostForwarding` | Whether Windows localhost reaches Linux services | `true` |

## Guided walkthrough

1. In PowerShell as administrator, install WSL.

   ```powershell
   wsl --install
   ```

2. Reboot when prompted, then let the distribution finish setup and create your UNIX user.
3. Confirm the architecture and the default distribution.

   ```powershell
   wsl --status
   wsl --list --verbose
   ```

4. Inside the distribution, confirm what you are running on.

   ```bash
   uname -r
   systemd-detect-virt
   ```

   Expect a `microsoft-standard-WSL2` kernel and `wsl` from the detector.

5. Create a working directory in the Linux filesystem, not on `/mnt/c`, and time a small operation in each place to see the difference for yourself.

   ```bash
   mkdir -p ~/lab && cd ~/lab
   time (for i in $(seq 1 500); do echo x > file$i; done)
   ```

   Repeat the same loop under `/mnt/c/Users/<your-user>/lab`. The second run is slower; how much depends on your disk and antivirus.

6. Enable systemd if a lesson needs it: create `/etc/wsl.conf` with `sudo` and an editor, add the `[boot]` section, then run `wsl --shutdown` from PowerShell and start again.
7. Confirm PID 1.

   ```bash
   ps -p 1 -o comm=
   ```

8. Take a note of what WSL cannot do, and keep it with your lab notes: boot, disks, LVM, RAID, kernel parameters, SELinux, real network interfaces.

## Common mistakes

### `WslRegisterDistribution failed with error: 0x80370102`

Cause: hardware virtualisation is disabled in firmware, or the Virtual Machine Platform feature is not enabled.

Fix: enable virtualisation, then in PowerShell as administrator run `dism.exe /online /enable-feature /featurename:VirtualMachinePlatform /all /norestart` and reboot.

### Everything is slow when working under `/mnt/c`

Cause: every file operation crosses the Windows boundary through 9P.

Fix: keep repositories and builds in the Linux home directory. Use `/mnt/c` only to move files in and out.

### Files created in Windows have mode `0777`

Cause: the 9P mount does not carry Linux permissions by default.

Fix: add `options="metadata"` to `[automount]` in `/etc/wsl.conf`, shut down, and start again. Do not try to enforce permissions on Windows files with `chmod` alone.

### `System has not been booted with systemd as init system (PID 1). Can't operate.`

Cause: systemd is not enabled, or you edited `/etc/wsl.conf` without restarting WSL.

Fix: check the file, then `wsl --shutdown` from PowerShell. Confirm with `ps -p 1 -o comm=`.

## Security notes

- The WSL distribution has its own account and password; changing the Windows password does not change it.
- Files under `/mnt/c` are as exposed as any Windows file. Do not store keys or credentials there.
- Interop lets Linux run Windows executables. That is convenient and also a path for a malicious script to reach Windows tools; keep untrusted code out of your distribution.
- Do not run the security module's exercises from WSL expecting isolation from Windows. Use a separate virtual machine.

## Who uses this

- System administrators: quick checks, scripting and file editing without a second machine.
- DevOps engineers: running the same tooling as CI, which is usually Linux.
- Network engineers: `dig`, `curl` and packet capture with Windows tooling alongside.
- Security practitioners: limited; isolation from the host is weaker than a dedicated VM.
- Support staff: reproduce a user's Linux problem on their own laptop.

## Debian and RHEL differences

| Task | WSL Ubuntu | WSL Rocky or Alma |
|---|---|---|
| Install from Microsoft store or `wsl --install -d` | `Ubuntu` | Distribution name as listed by `wsl --list --online` |
| Package manager | `apt` | `dnf` |
| systemd support | Supported through `wsl.conf` | Supported, distribution-dependent |
| SELinux | Not present | Usually not usable inside WSL |

## Exercises

**Beginner.** Install WSL, confirm the default version is 2, and record the kernel string.

**Intermediate.** Time the same 500-file loop in the Linux home directory and under `/mnt/c`. Record both times and explain the difference in two sentences.

**Challenge.** Enable systemd in your distribution, start a simple service such as `cron`, and prove it is running. Then list three lessons from `CURRICULUM.md` that this environment cannot honestly teach.

## Knowledge check

1. What is the difference between WSL1 and WSL2?
2. Why is `/mnt/c` slow for many small files?
3. Which file enables systemd, and what must happen for it to take effect?
4. Name two lessons that require a virtual machine rather than WSL.
5. Where do you set the memory limit for all WSL distributions?

## Summary and further reading

WSL2 is a real Linux kernel in a lightweight virtual machine on Windows. It is excellent for commands, text processing, scripting and file editing, and unsuitable for boot, storage, kernel and SELinux lessons. Keep work in the Linux filesystem, enable systemd only when a lesson needs it, and know which lab type each lesson requires.

- WSL documentation: <https://learn.microsoft.com/en-us/windows/wsl/>
- WSL configuration: <https://learn.microsoft.com/en-us/windows/wsl/wsl-config>
- Ubuntu on WSL: <https://documentation.ubuntu.com/wsl/>

## Navigation

Previous: [Installing Kali Linux](06-installing-kali-linux.md)
Next: [Containers as a throwaway lab](08-containers-as-a-lab.md)
Module: [Module 00 overview](README.md)
