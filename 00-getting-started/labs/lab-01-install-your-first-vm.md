# Lab 01: Install your first virtual machine

| | |
|---|---|
| Module | 00 |
| Time | 60 minutes |
| Environment | VirtualBox or KVM, plus an Ubuntu Server 26.04 LTS ISO |

## Goal

Build one working Ubuntu Server virtual machine from a verified image, then prove it is what you intended.

## Scenario

You have joined a team that administers eighty Linux servers. Before you touch any of them, your manager asks you to build a local copy of the standard server so you can practise safely. The build must be reproducible: someone else should be able to follow your notes and get the same machine.

## Setup

1. A machine with 16 GB RAM, 60 GB free disk and virtualisation enabled.
2. VirtualBox installed, or KVM with libvirt.
3. `ubuntu-26.04-live-server-amd64.iso` and `SHA256SUMS` downloaded from <https://releases.ubuntu.com/26.04/>.
4. A folder for lab notes.

Expected result of setup: `sha256sum -c SHA256SUMS` reports `OK` for the server image, and `VBoxManage --version` (or `virsh version`) prints a version.

## Tasks

1. Verify the ISO and record its digest in your notes.
2. Create a virtual machine with 4 GB RAM, 2 CPUs and a 25 GB disk, with EFI enabled.
3. Install Ubuntu Server with: entire disk, LVM, hostname `ubu-lab`, user `student`, OpenSSH server installed.
4. Log in and record the output of `lsb_release -a`, `hostnamectl` and `ip -br addr`.
5. Confirm the SSH service is enabled and running.
6. Take a snapshot named `fresh-install`.
7. Write a build note: eight to twelve numbered steps that would let a colleague rebuild the same machine.

## Hints

<details>
<summary>Hint 1</summary>

The installer's storage screen offers "Use an entire disk" and then a summary. Read the summary before confirming; it should show an EFI partition and an LVM volume group.

</details>

<details>
<summary>Hint 2</summary>

`systemctl status ssh --no-pager` prints `Loaded:` with `enabled` and `Active:` with `active (running)` when the service is installed and started at boot.

</details>

<details>
<summary>Hint 3</summary>

If the machine boots back into the installer, the ISO is still attached. Power off, remove it from the optical drive, then start again.

</details>

## Verification

Run these on the new machine and compare with the expected results.

```bash
grep -E 'PRETTY_NAME|VERSION_ID' /etc/os-release
hostnamectl | grep 'Static hostname'
ip -br addr show scope global
systemctl is-enabled ssh
systemctl is-active ssh
```

Expected: `Ubuntu 26.04.1 LTS`, hostname `ubu-lab`, one global IPv4 address, `enabled`, `active`.

Snapshot proof, on the host:

```bash
VBoxManage snapshot ubu-lab list
```

Expected: one snapshot named `fresh-install`.

## Solution

1. Checksum: `sha256sum -c SHA256SUMS 2>&1 | grep live-server` prints `OK`. Record the 64-character digest.
2. Machine: name `ubu-lab`, type Linux, version Ubuntu 64-bit, 4096 MB, 2 CPUs, 25 GB VDI dynamically allocated, EFI enabled, ISO attached to the optical drive.
3. Installer: language and keyboard, DHCP, entire disk with LVM, profile with hostname `ubu-lab` and user `student`, OpenSSH server ticked, no featured snaps.
4. After reboot, remove the ISO and log in.
5. Identity checks: `lsb_release -a` shows `Ubuntu 26.04.1 LTS` and codename `resolute`; `ip -br addr` shows `lo` and one `eth` or `en` interface with an address in your NAT range.
6. SSH: `systemctl is-enabled ssh` returns `enabled`; `is-active` returns `active`.
7. Snapshot: `VBoxManage snapshot ubu-lab take fresh-install` or the equivalent in the interface. Verify with `list`.

An alternative for step 3: keep the default DHCP address but reserve it on your lab network later, in module 09, so the address is stable without editing the guest.

## Cleanup

Keep the machine; modules 01 to 16 use it. If you must remove it, delete the machine and its disk from VirtualBox, then delete the folder under `~/VirtualBox VMs/ubu-lab`. Confirm with `VBoxManage list vms` that it is gone.
