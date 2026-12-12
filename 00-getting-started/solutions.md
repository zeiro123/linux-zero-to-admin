# Module 00 solutions

Worked answers, in the order of `exercises.md`. Commands are shown for the lab used in this module; your paths and versions will differ.

## Beginner

**1.** Three commands:

```bash
cat /etc/os-release | head -2
uname -r
hostnamectl | grep 'Static hostname'
```

`/etc/os-release` gives the distribution and version, `uname -r` the kernel, `hostnamectl` the hostname. The first is portable across distributions; the third needs systemd.

**2.** Create and show:

```bash
mkdir -p ~/lab/module00/{notes,scratch}
find ~/lab/module00 -type d
```

Brace expansion produces two directories in one command. `find` prints them; `tree` gives the same with indentation if installed.

**3.** Snapshot, change, restore:

```bash
sudo poweroff
VBoxManage snapshot ubu-lab take drill "exercise 3"
VBoxManage snapshot ubu-lab restore drill
```

Then start the machine and confirm your change is absent. The snapshot must exist before the change; restoring afterwards is what removes it.

**4.** `available` in `free -h` is the number that matters, not `free`. A host with 4 GB available cannot give 4 GB to a guest and keep running comfortably; the guest plus the host both need headroom. `df -h` decides whether the disk image fits at all.

**5.** The private key stays on your machine, mode 600; the public key goes to the server, mode 644. `ssh-keygen -lf key.pub` prints the fingerprint you compare when a provider shows one.

## Intermediate

**6.** Table:

| Check | Ubuntu 26.04 | Rocky 10 |
|---|---|---|
| Identity | `Ubuntu 26.04.1 LTS` | `Rocky Linux release 10.3 (Red Quartz)` |
| Package manager | `apt --version` | `dnf --version` |
| Kernel | `uname -r`, `-generic` suffix | `uname -r`, `el10` suffix |
| Package count | `dpkg -l \| grep -c '^ii'` | `rpm -qa \| wc -l` |
| Firewall | `sudo ufw status` | `sudo firewall-cmd --state` |

**7.** On GNU coreutils 9.4 the mismatch returns 1; on the uutils implementation on Ubuntu 26.04.1 it printed FAILED and returned 0. A script testing only `$?` would treat a tampered file as verified on the second. Test the output text as well, or compare digests explicitly.

**8.** `docker run --rm ubuntu:26.04 systemctl status` fails because the binary is absent from the base image, and even where present, PID 1 is your command, not systemd. Nothing supervises services in a container unless you add a supervisor.

**9.** Virtual machine: `kvm` or the hypervisor's name. WSL: `wsl`. Container on this host: `wsl`, because the container shares the WSL kernel and detection names the outer layer.

**10.** Add `[boot]` with `systemd=true` to `/etc/wsl.conf`, run `wsl --shutdown` from Windows, start again, then `ps -p 1 -o comm=` prints `systemd`.

## Challenge

**11.** A good build note has: checksum verification, machine specification, installer choices (storage, LVM, user, SSH), post-install checks, update step, snapshot step, and where the notes live. Order matters; a note that starts "install Ubuntu" without the checksum step is incomplete.

**12.** Name the snapshot with the date and the reason, for example `2026-12-14-before-m08-shrink`. Keep it local, note its size, and state the fallback: export an OVA first, or rebuild from the build note. A snapshot on the same disk is not a fallback for disk failure.

**13.** Rules should cover: NAT plus host-only, never bridged by default; snapshot before any storage, boot or network change; billing alert before any cloud resource and destroy the same day; never test against an employer, client or shared network. Each rule answers a specific failure the team could otherwise cause.

**14.** Deleting snapshots merges their changes into the parent; the machine may boot but the state you wanted is gone, and the exact message depends on the hypervisor. The lesson is that a snapshot has a lifetime and should be exported or cloned when it matters.

## Quiz answers

1. Hardware virtualisation extensions: Intel VT-x or AMD-V, which let guest code run on the processor for most instructions.
2. An image is a read-only set of layers; a container is a process started from an image with a writable layer, isolated by namespaces and limited by cgroups.
3. `systemd-detect-virt`.
4. `/etc/os-release`.
5. Memory the kernel estimates can be given to new work without swapping, after reclaiming cache; it is the realistic free-memory figure.
6. A volume group holding logical volumes, so filesystems can be created, grown and moved without repartitioning.
7. SELinux in enforcing mode, and firewalld.
8. It deletes the container when it exits.
9. A snapshot is an undo point on the same disk; a backup is an independent copy that survives losing that disk.
10. One machine: what you break, you rebuild, and nobody else is affected.
11. `sha256sum -c FILE`; check the printed `OK` or `FAILED`, and check the exit status, because implementations differ.
12. GNU coreutils. The uutils implementation shipped on Ubuntu 26.04.1 printed FAILED but returned 0 in this lab.
13. NAT for internet access plus a host-only adapter for machine-to-machine traffic; no bridged adapter.
14. Create `/etc/wsl.conf` with a `[boot]` section containing `systemd=true`, then run `wsl --shutdown` from Windows and start the distribution again.
15. `docker run --rm IMAGE ps -ef` shows only your command as PID 1; `systemctl` is absent from the base image.
16. `VBoxManage snapshot <vm> list`.
17. `[automount]` with `options="metadata"` in `/etc/wsl.conf`, followed by `wsl --shutdown`.
18. The private key must not be readable by others; `ssh` treats an open mode as unsafe and refuses to use it.
19. The tool is not wrong. The container shares the host's WSL kernel, and detection reports the outermost virtualisation it finds: one layer, not the whole stack.
20. Discard the image, download again from a different mirror, verify the new copy, and record the mirror, the digest and the result. Never install an unverified image, and never assume a failure was cosmetic.
