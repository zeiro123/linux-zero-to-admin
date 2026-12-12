# Lab environment

Every command in this course is meant to be run in something disposable. Three options, in order of fidelity:

| Option | Use it for | Fidelity |
|---|---|---|
| Virtual machine (VirtualBox or KVM) | Boot, systemd, disks, LVM, RAID, networking, encryption | Complete |
| WSL2 distribution | Command and text practice on Windows | Good for userspace, no real boot or disks |
| Container | Command, text and package practice | Userspace only, no systemd by default |

A container cannot honestly demonstrate boot, kernel modules, storage or networking; those lessons say so and require a virtual machine.

## Files here

- `compose.yaml`: Debian-family and RHEL-family containers for command practice
- `images/Dockerfile.debian`: Ubuntu 26.04 LTS with the command-line tools the course uses
- `images/Dockerfile.rhel`: Rocky Linux 10 with the same tools
- `vm/VIRTUALBOX.md`: build the two-VM lab by hand
- `vm/KVM.md`: the same lab with libvirt on a Linux host
- `vm/CLOUD.md`: one disposable cloud instance, with cost controls

## Rules

1. Snapshot before every lab. Recovery must take one action, not a rebuild.
2. Never point an exercise at a system that matters. No production hosts, no work laptops, no shared networks.
3. Detach host-only and bridged networks when you are finished, so a lab machine cannot reach anything you did not intend.
4. Destroy cloud instances the same day. A stopped instance can still bill for storage.
