---
title: Installing Ubuntu Server 26.04 LTS
module: 00
lesson: 04
difficulty: beginner
time: 50 minutes
prerequisites: [00-03]
---

# Installing Ubuntu Server 26.04 LTS

| | |
|---|---|
| Difficulty | Beginner |
| Estimated time | 50 minutes |
| Prerequisites | Lesson 00.03 |

## What you will be able to do

- Verify an installer image before you boot it.
- Install Ubuntu Server 26.04 LTS with a sensible disk layout, a named user and SSH enabled.
- Explain every choice the installer offers you, including the ones it makes for you.
- Log in for the first time and prove the system is what you asked for.
- Take a snapshot that returns you to a clean install in seconds.

## Why it matters

An administrator is asked to rebuild a web server that was compromised. They install from an image they have used before, without checking it, and the rebuild inherits a tampered package mirror configured in the image. Verification takes two minutes and removes an entire class of incident.

The same discipline applies to every choice on the installer: a machine built with the wrong disk layout is rebuilt, not repaired, six months later when a volume needs to grow.

## In plain language

Installing a server is like moving into a flat. You choose the size, you decide which rooms are which, you get the keys, and you check that the locks work before you bring anything valuable inside.

The installer asks a small number of questions. Most of them can be answered with the default; the three that matter are the disk layout, the user account, and whether the SSH service is switched on.

## Technically

Ubuntu Server uses an installer called Subiquity. It runs a live environment from the boot medium, collects your answers, and then writes the target system. On a UEFI machine it creates an EFI System Partition (ESP) formatted FAT32, mounted at `/boot/efi`, and a root filesystem, by default ext4 inside an LVM volume group.

LVM (Logical Volume Manager) inserts a layer between partitions and filesystems, so a filesystem can grow later without repartitioning. That is why the default layout uses it. Module 08 teaches LVM properly; for now, accept the default and know why it is there.

The installer's user account is a normal account with sudo rights. The root account is locked by default on Ubuntu: you administer through `sudo`, which logs what was run.

## Diagram

```mermaid
flowchart LR
    ISO[Installer image] --> LIVE[Live environment in memory]
    LIVE --> Q[Installer questions]
    Q --> ESP[EFI System Partition FAT32]
    Q --> LVM[LVM volume group]
    LVM --> ROOT[Root filesystem ext4]
    Q --> USER[User account with sudo]
    Q --> SSH[OpenSSH server enabled]
    ESP --> BOOT[First boot]
    ROOT --> BOOT
    USER --> BOOT
    SSH --> BOOT
```

The install writes a small FAT32 partition for the bootloader, an LVM volume group holding the root filesystem, one account, and optionally the SSH service.

## Commands

### sha256sum

Purpose: compute a file's SHA-256 digest, a 256-bit fingerprint of its content.

Syntax: `sha256sum <file>`

```bash
sha256sum demo.iso
```

```text
641b1bab6447754a8c8cb6ea3028c704715123ed2414cbba8029e188f3389f32  demo.iso
```

Line by line: the first field is the digest in hexadecimal, 64 characters. The two spaces and the filename follow. Change one byte anywhere in the file and the digest changes completely; there is no way to edit a file and keep the digest.

### sha256sum --check

Purpose: compare a file against a list of published digests.

Syntax: `sha256sum -c <digest-file>`

```bash
sha256sum -c SHA256SUMS
```

```text
demo.iso: OK
```

The vendor publishes a file in this exact format. Here is the real one for Ubuntu 26.04, fetched from <https://releases.ubuntu.com/26.04/SHA256SUMS>:

```text
487f87faaf547ea30e0aba4d5b53346292571256b25333a978db1692bcee9dd2 *ubuntu-26.04-desktop-amd64.iso
dec49008a71f6098d0bcfc822021f4d042d5f2db279e4d75bdd981304f1ca5d9 *ubuntu-26.04-live-server-amd64.iso
96c7f5fb28a7fe28245331f9bfbe4375f18dd29a4850116ad3c4f60f6700c55c *ubuntu-26.04-wsl-amd64.wsl
```

Line by line: one line per file. The digest, then a space, then `*` meaning the file is read in binary mode (on Windows line endings this matters), then the filename. Download the ISO and this file into the same folder and run the check; a match prints `OK` for your file.

### The exit status trap you must know about

When a check fails, the text says `FAILED`. Whether the command's exit status reflects that depends on which `sha256sum` your distribution ships. Both of the following were run on real systems while writing this lesson.

GNU coreutils 9.4, on Ubuntu 24.04:

```text
demo.iso: OK
first=0
demo.iso: FAILED
sha256sum: WARNING: 1 computed checksum did NOT match
second=1
```

uutils coreutils 0.8.0, the implementation shipped as `/usr/bin/sha256sum` on Ubuntu 26.04 in this lab:

```text
sha256sum (uutils coreutils) 0.8.0
demo.iso: FAILED
sha256sum: WARNING: 1 computed checksum did NOT match
status=0
```

Line by line: the classic GNU tool returns `1` on mismatch, which is what every "verify in a script" recipe assumes. The uutils implementation on this system printed `FAILED` and returned `0`, so a script testing only `$?` would treat a tampered file as verified. Check `sha256sum --version` before you trust an exit status, and in scripts test the output text as well. This is a real difference between implementations, not a typing mistake, and it is exactly the kind of assumption that a verification step exists to catch.

### Post-install checks

```bash
lsb_release -a
```

```text
Distributor ID:	Ubuntu
Description:	Ubuntu 26.04.1 LTS
Release:	26.04
Codename:	resolute
```

Line by line: `Description` is what the system calls itself; `Release` is the numeric version you will quote in a ticket; `Codename` appears in package sources. `lsb_release` needs the `lsb-release` package, which the server installer includes.

```bash
ip -br addr
```

```text
lo               UNKNOWN        127.0.0.1/8 10.255.255.254/32 ::1/128
eth0             UP             172.18.195.35/20 fe80::215:5dff:fe8b:db91/64
```

Line by line: `-br` means brief, one interface per line. `lo` is loopback, always present. `eth0` is the first network interface, `UP` means the link is administratively up, and the addresses follow: an IPv4 address with its prefix length, then an IPv6 link-local address. Your interface may be called `ens33` or `enp0s3`; the names come from firmware and bus position, not from the order the installer found them.

## Files and configuration

| Path | Purpose |
|---|---|
| `/etc/os-release` | Distribution identity, read by scripts |
| `/etc/netplan/*.yaml` | Network configuration on Ubuntu Server |
| `/etc/ssh/sshd_config` | SSH server configuration |
| `/etc/fstab` | Filesystems mounted at boot |
| `/etc/subiquity/` | Installer logs, useful when an install fails |
| `/var/log/installer/` | Detailed installation log on the installed system |

Field by field, for `/etc/netplan/50-cloud-init.yaml`, the file the installer leaves behind on a server with DHCP:

| Field | Meaning | Typical value |
|---|---|---|
| `network.version` | Netplan syntax version | `2` |
| `ethernets.<name>` | The interface block, named as the kernel names it | `eth0` |
| `dhcp4` | Whether to obtain IPv4 by DHCP | `true` |
| `addresses` | Static addresses, with prefix length | `192.168.56.20/24` |
| `routes` | Static routes, including the default gateway | `to: default, via: 192.168.56.1` |
| `nameservers.addresses` | DNS servers | `192.168.56.1` |

## Guided walkthrough

1. Download `ubuntu-26.04-live-server-amd64.iso` and `SHA256SUMS` from <https://releases.ubuntu.com/26.04/> into the same folder.
2. Verify the download. Expect `OK` for the server image, and read the exit status as well as the text.

   ```bash
   sha256sum -c SHA256SUMS 2>&1 | grep live-server
   ```

3. Create a VirtualBox machine: 4 GB RAM, 2 CPUs, 25 GB disk, EFI enabled, ISO attached. Take no snapshot yet; there is nothing to save.
4. Boot. The installer's first screen offers "Try or install Ubuntu Server". Choose install.
5. Language and keyboard: choose your layout. The keyboard choice affects `#` and `|` in the shell later, so test them at the prompt once installed.
6. Network: leave DHCP for now. Note the address the installer shows; you will verify it after reboot.
7. Storage: choose "Use an entire disk" and leave LVM selected. Confirm the summary shows an ESP and a root volume.
8. Profile: a real name, a server name such as `ubu-lab`, a username such as `student`, and a strong password. This account gets sudo.
9. SSH: tick "Install OpenSSH server". Without it you can only use the console.
10. Featured snaps: install none. You will add software deliberately, in module 07.
11. Review the summary, then install. When it finishes, reboot and remove the ISO from the virtual optical drive.
12. Log in at the console and confirm the system.

    ```bash
    lsb_release -a
    hostnamectl
    ip -br addr
    ```

13. Check that the SSH service is running and enabled at boot.

    ```bash
    systemctl status ssh --no-pager
    ```

    Expect `Active: active (running)` and `Loaded: ... enabled`. Press `q` if the output is paged.

14. Take a snapshot named `fresh-install` before changing anything else.

## Common mistakes

### `WARNING: 1 computed checksum did NOT match`

Cause: an incomplete or corrupted download, or the wrong file.

Fix: delete the ISO and download again. If it fails twice, try a different mirror and check your connection. Never install from an image that failed verification.

### The machine boots to the installer again after installation

Cause: the ISO is still attached and first in the boot order.

Fix: power off, remove the ISO from the virtual optical drive, then start again.

### `Permission denied (publickey)` when connecting over SSH

Cause: the server has SSH enabled but the client offered no key, and password authentication is the only method configured.

Fix: connect with a password for now; module 10 replaces this with keys. Confirm the server's address with `ip -br addr` at the console.

### The installer offered no SSH option

Cause: the "Ubuntu Server" edition was chosen but the SSH step is easy to skip in the flow.

Fix: install `openssh-server` afterwards with `sudo apt install openssh-server`, then `sudo systemctl enable --now ssh`. Doing it later is fine; forgetting it and wondering why nothing connects is the usual trap.

## Security notes

- Verify the image before booting it. The uutils exit-status behaviour above shows why verification must be read, not assumed.
- Do not enable password authentication on an internet-facing server. Module 10 covers keys and hardening.
- Do not reuse the lab password anywhere. The lab is disposable; your habits are not.
- Ubuntu Server has no firewall enabled by default. Module 13 installs and configures one.
- The installer writes logs containing your username and network details; they are readable by root only, but do not paste them publicly without reading them first.

## Who uses this

- System administrators: build a reference machine once, snapshot it, rebuild from it.
- DevOps engineers: the same decisions appear in cloud images and in provisioning templates.
- Network engineers: note the interface naming and the netplan file; module 09 builds on both.
- Security practitioners: an unverified installer is an unverified trust boundary.
- Support staff: knowing the install flow lets you talk a user through a rebuild.

## Debian and RHEL differences

| Task | Debian family | RHEL family |
|---|---|---|
| Installer | Subiquity | Anaconda |
| Network configuration | netplan, then systemd-networkd or NetworkManager | NetworkManager with `nmcli` |
| Firewall | `ufw` if installed, inactive by default | `firewalld` enabled by default |
| SSH package | `openssh-server` | `openssh-server` |
| Default filesystem | ext4 inside LVM | XFS inside LVM |
| Root account | Locked, sudo only | Root password set during install, sudo for the user |

## Exercises

**Beginner.** Install Ubuntu Server, then prove in three commands that it is 26.04, has the hostname you chose, and has an address.

**Intermediate.** Reinstall, this time choosing a manual layout with a separate `/var` volume of 5 GB. Record why the installer objected, if it did, and how you resolved it.

**Challenge.** Deliberately corrupt one byte of a copy of an ISO and run the check twice: once reading the output, once testing only the exit status. Explain, in writing, what a script that tests only the exit status would conclude on each of the two `sha256sum` implementations.

## Knowledge check

1. What is the EFI System Partition for, and which filesystem does it use?
2. Why does Ubuntu lock the root account?
3. What does LVM add between a partition and a filesystem?
4. On which systems does `sha256sum -c` return a non-zero exit status on mismatch, and why does that matter?
5. Where does the installer record its decisions on the installed system?

## Summary and further reading

Install from a verified image, accept LVM for the root filesystem, create one named user, enable SSH, and snapshot the result. Verify the machine afterwards with `lsb_release`, `hostnamectl` and `ip`. Treat checksum verification as something you read, not something you assume, because implementations differ.

- Ubuntu Server documentation: <https://documentation.ubuntu.com/server/>
- Ubuntu 26.04 LTS release notes: <https://documentation.ubuntu.com/release-notes/26.04/>
- Subiquity installer documentation: <https://documentation.ubuntu.com/server/reference/installation/>

## Navigation

Previous: [Installing VirtualBox](03-installing-virtualbox.md)
Next: [Installing Rocky Linux](05-installing-rocky-linux.md)
Module: [Module 00 overview](README.md)
