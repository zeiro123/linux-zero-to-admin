# Building the lab in VirtualBox

Two virtual machines are enough for the whole course: one Ubuntu Server 26.04 LTS and one Rocky Linux 10. A third, Kali, is optional and only for the security module.

## Host requirements

- 64-bit host with virtualisation enabled in firmware (VT-x or AMD-V)
- 16 GB RAM recommended: 4 GB for Ubuntu, 4 GB for Rocky, 8 GB left for the host
- 60 GB free disk: 25 GB per server is comfortable

## Steps

1. Download the installer ISO from the vendor site and verify its checksum (lesson 00.04 shows how).
2. Create a machine: type Linux, version Ubuntu (64-bit) or Red Hat (64-bit), 4 GB RAM, 2 CPUs, 25 GB disk, VDI, dynamically allocated.
3. Attach the ISO under Storage, start the machine, and install with the defaults the lessons describe.
4. After first boot, install guest additions only if you need shared folders or a shared clipboard; they are not required for the course.
5. Take a snapshot named `fresh-install` before changing anything.

## Networking

Use NAT for internet access and a host-only adapter for machine-to-machine traffic. Host-only networks are private to your computer and cannot reach your employer's network.

| Adapter | Mode | Purpose |
|---|---|---|
| 1 | NAT | Package downloads and updates |
| 2 | Host-only | SSH between the two lab machines |

## Snapshots

Snapshot before every lab that changes storage, boot or networking. Name them with the module and lesson, for example `m08-l04-before-lvm`. Restoring is one click and takes seconds; rebuilding is an evening.
