---
title: Installing Rocky Linux
module: 00
lesson: 05
difficulty: beginner
time: 50 minutes
prerequisites: [00-04]
---

# Installing Rocky Linux

| | |
|---|---|
| Difficulty | Beginner |
| Estimated time | 50 minutes |
| Prerequisites | Lesson 00.04 |

## What you will be able to do

- Install Rocky Linux 10 with the Anaconda installer and a layout comparable to your Ubuntu machine.
- Explain what a RHEL-compatible rebuild is and why it matters to an employer.
- Recognise the defaults that differ from Ubuntu: SELinux, firewalld, XFS, `dnf`, the `wheel` group.
- Verify the installed system and take a snapshot.

## Why it matters

Most enterprises that run Linux in a datacenter run a Red Hat family distribution. An administrator who only knows Ubuntu will meet `dnf`, `firewalld` and SELinux on their first day and will disable the security controls because they do not understand them. Building a RHEL-family machine now means those tools are familiar before they matter.

## In plain language

Ubuntu and Rocky are both Linux, but they are two different house styles: different light switches, different fuse boxes, same electricity.

Rocky is built from the same source code as Red Hat Enterprise Linux, with the branding removed. Software written for RHEL generally runs unchanged. That compatibility is why companies use it: they get the enterprise platform without a subscription, and the skills transfer directly to a paying customer.

## Technically

Rocky Linux is a **downstream rebuild**: Red Hat publishes the source packages of RHEL, and the Rocky project rebuilds and redistributes them under its own name. AlmaLinux and Oracle Linux do the same. The result is binary-compatible with RHEL at the package level, which is why vendor software certified for RHEL 10 is normally certified for Rocky 10 as well.

The installer is **Anaconda**, which presents an installation summary rather than a linear question flow. Two screens carry the decisions: Software Selection and Installation Destination.

Defaults that differ from Ubuntu, and matter from the first login:

| Area | Rocky default | Ubuntu default |
|---|---|---|
| Mandatory access control | SELinux enforcing | AppArmor |
| Firewall | firewalld enabled | none active |
| Root filesystem | XFS | ext4 |
| Package manager | `dnf` | `apt` |
| Administrative group | `wheel` | `sudo` |
| Service manager | systemd | systemd |

## Diagram

```mermaid
flowchart TD
    A[Anaconda starts] --> B[Installation summary]
    B --> C[Software selection: minimal]
    B --> D[Installation destination: automatic, LVM]
    B --> E[Network and hostname]
    B --> F[Root password and user account]
    C --> G[Install]
    D --> G
    E --> G
    F --> G
    G --> H[SELinux relabel on first boot]
    H --> I[Login]
```

The summary screen is the whole installer: every item is a link that opens a dialog. The install itself is fast; the first boot does an SELinux relabel and takes longer than you expect.

## Commands

### cat /etc/redhat-release

Purpose: print the distribution release in the RHEL family's traditional format.

```bash
cat /etc/redhat-release
```

Output from the Rocky Linux 10 container image used while writing this lesson:

```text
Rocky Linux release 10.3 (Red Quartz)
```

Line by line: product name, release number, and the release's code name in brackets. Scripts sometimes parse this file, which is why the wording is stable across the family. On an installed system the same information is available from `/etc/os-release`, which is the portable choice.

### dnf --version

Purpose: report the package manager version and the Python or C implementation behind it.

```bash
dnf --version
```

```text
4.20.0
  Installed: dnf-0:4.20.0-28.el10.rocky.0.1.noarch at Fri Nov 13 01:27:55 2026
```

Line by line: the bare number is the command-line interface version. The `Installed:` line gives the full package identifier: name, epoch, version, release, architecture. `el10` in the release string means Enterprise Linux 10, and `rocky.0.1` marks the rebuild. When you report a package problem, this string is what a vendor asks for.

### rpm

Purpose: query the package database directly, without `dnf` in the way.

```bash
rpm -q dnf
```

```text
dnf-4.20.0-28.el10.rocky.0.1.noarch
```

Common options:

| Option | Effect |
|---|---|
| `-q` | Query whether a package is installed |
| `-qa` | List every installed package |
| `-qf <file>` | Which package owns this file |
| `-ql <package>` | Which files this package installed |

Module 07 covers the full set; here `rpm -q` is the quick check that the system is what you think it is.

### sestatus

Purpose: report SELinux mode and policy.

```bash
sestatus
```

On an installed Rocky system, expect `SELinux status: enabled`, `Current mode: enforcing`, and a policy name such as `targeted`. The command is not present in the minimal container image used for the captures above, because that image ships no SELinux userspace tools; on a real installation it is part of the base system. Module 13 teaches the modes, contexts and how to read a denial.

## Files and configuration

| Path | Purpose |
|---|---|
| `/etc/redhat-release` | Release string in the family's traditional format |
| `/etc/os-release` | Portable identity file |
| `/etc/selinux/config` | SELinux mode at boot: `enforcing`, `permissive`, `disabled` |
| `/etc/dnf/dnf.conf` | Package manager settings, including `installonly_limit` |
| `/etc/yum.repos.d/*.repo` | Repository definitions |
| `/etc/firewalld/zones/public.xml` | Permanent rules for the default zone |

Field by field, for `/etc/selinux/config`:

| Field | Meaning | Typical value |
|---|---|---|
| `SELINUX=` | Mode at boot | `enforcing` |
| `SELINUXTYPE=` | Policy in use | `targeted` |

Changing `SELINUX=` requires a reboot to take effect, and switching to `disabled` triggers a full relabel when you switch back. Lesson 13.08 explains why you should solve the problem instead of changing the mode.

## Guided walkthrough

1. Download the Rocky Linux 10 DVD or minimal ISO from <https://rockylinux.org/download> and verify it with the published checksum, exactly as in lesson 00.04.
2. Create a VirtualBox machine: 4 GB RAM, 2 CPUs, 25 GB disk, EFI enabled. Rocky 10 installs in UEFI mode by default.
3. Boot the ISO and choose "Install Rocky Linux 10".
4. Language and keyboard: choose your layout.
5. Installation Destination: select the disk, leave automatic partitioning with LVM selected. Confirm an EFI partition appears in the summary.
6. Software Selection: choose "Minimal Install". A server does not need a desktop, and fewer packages mean fewer things to patch.
7. Network and Hostname: switch the interface on and set the hostname to `rocky-lab`.
8. Root Password: set a strong password. Unlike Ubuntu, Rocky expects you to secure root; leaving it locked is also valid if you create an administrative user.
9. User Creation: create `student`, tick "Make this user administrator" so the account joins `wheel`.
10. Begin installation, set the root password and user when prompted, then reboot and remove the ISO.
11. Log in and verify:

    ```bash
    cat /etc/redhat-release
    hostnamectl
    ip -br addr
    ```

12. Check SELinux and the firewall, which are the two differences you will meet in every later module.

    ```bash
    sestatus
    sudo firewall-cmd --state
    ```

    Expect `running` from the firewall. Expect `enforcing` from SELinux.
13. Update the system, then snapshot it.

    ```bash
    sudo dnf -y upgrade
    ```

## Common mistakes

### `This system is not registered with an entitlement server`

Cause: you are on RHEL, not Rocky, and the subscription is missing. Rocky does not need a subscription.

Fix: confirm which distribution you actually installed with `cat /etc/os-release`. If it says Red Hat, you need to register with `subscription-manager` or install Rocky instead.

### `Permission denied` after adding a user to `wheel`

Cause: group membership is applied at login. The current session still has the old group list.

Fix: log out and back in, or run `newgrp wheel`. Verify with `id`.

### SELinux blocks a service you just configured

Cause: the service is running with the wrong file context, or is trying to bind a port not labelled for it.

Fix: read the denial with `sudo ausearch -m AVC -ts recent` and fix the context with `restorecon` or the correct `semanage` command. Do not set the system to permissive; module 13 teaches the repair.

### The installer cannot find the disk

Cause: the virtual disk controller is not one the installer's driver set expects, or the disk is attached after boot.

Fix: use SATA or NVMe in the virtual machine settings, and attach the disk before starting the installer.

## Security notes

- Rocky enables SELinux and firewalld by default. That is the correct starting point; a problem with either is a configuration problem, not a reason to disable it.
- Keep the root password strong even in the lab, because habits transfer.
- Update before you snapshot, so your baseline is patched.
- The `wheel` group is the RHEL-family equivalent of Ubuntu's `sudo` group; module 04 covers delegating privilege precisely.

## Who uses this

- System administrators: the majority of enterprise Linux servers are this family.
- DevOps engineers: container base images and CI runners often use it.
- Network engineers: appliances frequently run a RHEL rebuild underneath.
- Security practitioners: SELinux is a control you must be able to read and repair.
- Support staff: vendor instructions are usually written for this family first.

## Debian and RHEL differences

| Task | Debian family | RHEL family |
|---|---|---|
| Update all packages | `sudo apt update && sudo apt upgrade` | `sudo dnf upgrade` |
| Install a package | `sudo apt install nginx` | `sudo dnf install nginx` |
| Firewall status | `sudo ufw status` | `sudo firewall-cmd --state` |
| MAC status | `sudo aa-status` | `sestatus` |
| Admin group | `sudo` | `wheel` |
| Default filesystem | ext4 | XFS |

## Exercises

**Beginner.** Install Rocky, then prove its version, hostname, address, SELinux mode and firewall state in five commands.

**Intermediate.** Compare `rpm -qa | wc -l` on your Rocky machine with `dpkg -l | wc -l` on your Ubuntu machine. Explain the difference.

**Challenge.** Break SELinux deliberately on a test machine by moving a service's document root, then diagnose and repair it without changing the mode. Record the denial text and the command that fixed it.

## Knowledge check

1. What is a downstream rebuild, and why does vendor certification carry over?
2. Which two security controls are enabled by default on Rocky but not on Ubuntu Server?
3. What does `el10` mean in a package release string?
4. Why does adding a user to `wheel` not take effect in the current shell?
5. Where is the boot-time SELinux mode configured?

## Summary and further reading

Rocky Linux is the RHEL family without a subscription: same packages, same tools, same defaults. Install minimal, keep SELinux enforcing, enable the firewall, create a `wheel` user, update, then snapshot. The commands you learn here transfer to RHEL and to AlmaLinux unchanged.

- Rocky Linux documentation: <https://docs.rockylinux.org/>
- Rocky Linux download: <https://rockylinux.org/download>
- SELinux project source and documentation: <https://github.com/SELinuxProject/selinux>

## Navigation

Previous: [Installing Ubuntu Server](04-installing-ubuntu-server.md)
Next: [Installing Kali Linux](06-installing-kali-linux.md)
Module: [Module 00 overview](README.md)
