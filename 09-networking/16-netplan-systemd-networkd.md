---
title: netplan and systemd-networkd
module: 09
lesson: 16
difficulty: intermediate
time: 25 minutes
prerequisites: [09-15]
---

# netplan and systemd-networkd

| | |
|---|---|
| Difficulty | Intermediate |
| Estimated time | 25 minutes |
| Prerequisites | Lesson 09.15 |

## What you will be able to do

- Read a netplan YAML file and say which renderer applies it.
- Configure static addressing and DNS without breaking the boot.
- Apply and verify a change safely.
- Choose between netplan, networkd and NetworkManager on a server.

## Why it matters

Ubuntu Server uses netplan, which writes configuration for either NetworkManager or systemd-networkd. YAML is unforgiving: one wrong indent and the interface has no address at boot, which is a remote-hands situation.

## In plain language

netplan is a description file. A backend (networkd or NetworkManager) reads what netplan wrote and configures the kernel.

You edit YAML, run `netplan apply`, and the backend does the rest.

## Technically

Files live in `/etc/netplan/*.yaml`, read in filename order, with later files overriding earlier ones. Top-level keys: `network.version: 2`, `ethernets`, `bonds`, `bridges`, `vlans`.

`renderer` selects the backend per device. `dhcp4: true` or `addresses: [10.0.1.10/24]` with `routes` and `nameservers` configure the interface.

`netplan try` applies with an automatic rollback if you do not confirm, which is the safe way to change a remote host.

## Diagram

```mermaid
flowchart LR
    Y["/etc/netplan/*.yaml"] --> N[netplan generate]
    N --> B{renderer}
    B --> W[systemd-networkd]
    B --> M[NetworkManager]
    W --> K[kernel configuration]
    M --> K
```

YAML is the source; the renderer is the mechanism.

## Commands

### A minimal static configuration

```yaml
network:
  version: 2
  renderer: networkd
  ethernets:
    eth0:
      dhcp4: false
      addresses: [10.0.1.10/24]
      routes:
        - to: default
          via: 10.0.1.254
      nameservers:
        addresses: [10.0.1.53, 1.1.1.1]
```

Line by line: `version: 2` is required; `dhcp4: false` prevents a lease from overriding the static address; the default route is expressed as `to: default`; DNS lives under `nameservers`. Indentation is two spaces, and there are no tabs.

### Applying safely

```bash
sudo netplan try
sudo netplan apply
networkctl status eth0 | head -8
```

Line by line: `try` applies and asks for confirmation, reverting automatically if you do not answer, which protects a remote session. `apply` is immediate and permanent. `networkctl` reports what networkd actually did.

## Files and configuration

| Path | Purpose |
|---|---|
| `/etc/netplan/*.yaml` | Configuration |
| `/run/systemd/network/` | Generated unit files |
| `/etc/systemd/network/` | Direct networkd configuration |
| `networkctl` | networkd state |
| `netplan get` | Effective merged YAML |

## Guided walkthrough

These need netplan, which is Ubuntu-specific and absent from the capture container; run them on the module 00 VM.

1. Read the current configuration.

   ```bash
   ls /etc/netplan/; sudo netplan get all
   ```

2. Back up and edit.

   ```bash
   sudo cp /etc/netplan/50-cloud-init.yaml /root/netplan.bak
   sudoedit /etc/netplan/50-cloud-init.yaml
   ```

3. Apply with rollback protection.

   ```bash
   sudo netplan try
   ```

4. Verify from the backend and the kernel.

   ```bash
   networkctl status --no-pager | head -20; ip -brief addr
   ```

## Common mistakes

### Tabs in YAML

Cause: an editor inserted them.

Fix: YAML forbids tabs for indentation. `netplan generate` reports the line.

### Telemetry: applying a broken config on a remote host

Cause: `netplan apply` is immediate.

Fix: `netplan try`, or keep an out-of-band console.

### Two files defining the same interface

Cause: cloud-init and a manual file.

Fix: later filenames win; consolidate or disable the cloud-init one.

### `dhcp4: true` left on with static addresses

Cause: both look harmless.

Fix: the lease can override addressing. Set it false explicitly.

## Security notes

- A wrong default route is a silent redirect of all traffic; verify after every change.
- `netplan apply` can briefly drop connectivity, which may interrupt a capture or a session.
- Configuration files hold no secrets, but Wi-Fi and VPN sections can; keep permissions strict.
- Renderer choice matters for auditing: one file, two possible backends.

## Who uses this

- System administrators: Ubuntu Server fleets.
- DevOps engineers: cloud-init and image building.
- Network engineers: interface configuration.
- Security practitioners: verifying what the host actually uses.
- Support staff: "the server lost its address after a reboot".

## Debian and RHEL differences

| Item | Debian family | RHEL family |
|---|---|---|
| netplan | Ubuntu only | absent |
| Default server config | `/etc/network/interfaces` on Debian | NetworkManager key files |
| networkd | available | available |

## Exercises

**Beginner.** Write a netplan stanza for a DHCP interface with a static DNS override.

**Intermediate.** Convert a static IPv4 configuration into netplan YAML and apply it with rollback protection.

**Challenge.** A remote server must change its address without losing your session. Write the sequence, including the rollback mechanism and the recovery path if it fails.

## Knowledge check

1. What does netplan write, and who reads it?
2. Which key selects the backend?
3. What does `netplan try` do differently from `apply`?
4. Why can tabs break the file?
5. Which file wins when two define the same interface?

## Summary and further reading

netplan is YAML that generates backend configuration. Use `try` on remote hosts, verify with `networkctl` and `ip`, and keep one file per purpose.

- `man 5 netplan`, `man 1 netplan`
- `man 1 networkctl`

## Navigation

Previous: [nmcli and NetworkManager](15-nmcli-networkmanager.md)
Next: [Bonding, VLANs and bridges](17-bonding-vlans-and-bridges.md)
Module: [Module 09 overview](README.md)
