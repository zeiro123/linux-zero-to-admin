# Lab 02: Build the Debian and RHEL-family pair

| | |
|---|---|
| Module | 00 |
| Time | 75 minutes |
| Environment | VirtualBox or KVM, Ubuntu ISO, Rocky Linux 10 ISO |

## Goal

Run the same five checks on two different distribution families and explain every difference you find.

## Scenario

A vendor's installation instructions assume Red Hat. Your team runs Ubuntu. Before you translate the instructions, you build both systems so you can see exactly which steps differ and which are identical.

## Setup

1. Lab 01 finished: a working `ubu-lab`.
2. `Rocky-10-x86_64-dvd.iso` (or the minimal ISO) from <https://rockylinux.org/download>, verified.
3. A host-only network, or two NAT machines on the same host.

Expected result of setup: `ubu-lab` boots to a login prompt, and the Rocky ISO verifies.

## Tasks

1. Build `rocky-lab` with 4 GB RAM, 2 CPUs, 25 GB disk, EFI, minimal install, hostname `rocky-lab`, user `student` in `wheel`, root password set.
2. On both machines, run and record: `cat /etc/os-release`, the package manager version, the kernel release, the number of installed packages, and the state of the firewall and mandatory access control.
3. Build a comparison table with one row per check and one column per distribution.
4. Identify the two commands you would run to install the same package (`curl`) on each.
5. Write three sentences explaining to a colleague which differences matter for daily administration and which do not.

## Hints

<details>
<summary>Hint 1</summary>

Package counts: `dpkg -l | grep -c '^ii'` on Ubuntu, `rpm -qa | wc -l` on Rocky.

</details>

<details>
<summary>Hint 2</summary>

Firewall state: `sudo ufw status` on Ubuntu answers `Status: inactive` by default; `sudo firewall-cmd --state` on Rocky answers `running`.

</details>

<details>
<summary>Hint 3</summary>

Mandatory access control: `sudo aa-status` on Ubuntu lists profiles; `sestatus` on Rocky reports the mode. Rocky should say `enforcing`.

</details>

## Verification

```bash
# Ubuntu
grep PRETTY_NAME /etc/os-release; apt --version | head -1; uname -r
# Rocky
grep PRETTY_NAME /etc/os-release; dnf --version | head -1; uname -r
```

Expected: two different distribution names, two different package managers, and kernels with different version strings. If either machine reports the other's package manager, you are not where you think you are.

## Solution

| Check | Ubuntu 26.04 LTS | Rocky Linux 10 |
|---|---|---|
| Identity | `Ubuntu 26.04.1 LTS` | `Rocky Linux release 10.3 (Red Quartz)` |
| Packages | `apt`, `dpkg` | `dnf`, `rpm` |
| Kernel | distribution kernel, `-generic` suffix | distribution kernel, `el10` suffix |
| Firewall | none active by default | firewalld, running |
| MAC | AppArmor | SELinux, enforcing |

Install `curl`: `sudo apt install curl` on Ubuntu, `sudo dnf install curl` on Rocky.

The differences that matter daily: package manager, firewall and MAC tooling, and the location of network configuration. The differences that do not: the kernel version number, the file layout (both follow the FHS), and the shell.

## Cleanup

Keep both machines. If you need the disk back, shut both down and delete the snapshots first, then the machines, then the folders under `~/VirtualBox VMs/`.
