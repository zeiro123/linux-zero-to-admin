---
title: nmcli and NetworkManager
module: 09
lesson: 15
difficulty: intermediate
time: 30 minutes
prerequisites: [09-14]
---

# nmcli and NetworkManager

| | |
|---|---|
| Difficulty | Intermediate |
| Estimated time | 30 minutes |
| Prerequisites | Lesson 09.14 |

## What you will be able to do

- List, inspect and modify connection profiles with `nmcli`.
- Set static addressing and DNS on a profile.
- Explain connections versus devices.
- Troubleshoot with `nmcli device show` rather than guessing.

## Why it matters

NetworkManager is the default on desktops and on many servers, and it owns the configuration that `ip` changes are not. If you edit `/etc/network/interfaces` on a system whose manager is NetworkManager, nothing happens, and the reason is not obvious.

## In plain language

A connection is a saved profile: addresses, gateway, DNS, and which device it may use. A device is the interface. NetworkManager activates a connection on a device.

Profiles persist; `ip` commands do not.

## Technically

`nmcli connection` manages profiles, `nmcli device` manages interfaces. A profile can be active on one device at a time, and several profiles can exist for the same device, one active.

Key properties: `ipv4.method manual|auto`, `ipv4.addresses`, `ipv4.gateway`, `ipv4.dns`, `autoconnect`, `connection.interface-name`.

`nmcli` writes to `/etc/NetworkManager/system-connections/` as key files.

## Diagram

```mermaid
flowchart LR
    P[connection profile] --> A{activated on}
    A --> D[device eth0]
    D --> K[kernel: addresses and routes]
```

Profiles are files; the kernel only sees the result.

## Commands

### Inventory

```bash
nmcli device status
nmcli connection show
```

Line by line: the first lists devices with their state and the connection using them; the second lists saved profiles. A device in `disconnected` state with a profile present usually means autoconnect is off or the profile does not match.

### A static profile

```bash
sudo nmcli connection add type ethernet con-name lab-static ifname eth0 \
  ipv4.method manual ipv4.addresses 10.0.1.10/24 ipv4.gateway 10.0.1.254 ipv4.dns 10.0.1.53
sudo nmcli connection up lab-static
nmcli device show eth0 | grep -E 'IP4.ADDRESS|IP4.GATEWAY|IP4.DNS'
```

Line by line: the profile is created and activated; `device show` then reports what the device actually has, which is the check that matters. If `IP4.ADDRESS` is missing, the profile did not activate.

## Files and configuration

| Path or command | Purpose |
|---|---|
| `/etc/NetworkManager/system-connections/` | Profile files |
| `/etc/NetworkManager/NetworkManager.conf` | Manager configuration |
| `nmcli device show` | Effective state |
| `nmcli connection modify` | Change a profile |
| `nmcli general status` | Manager state |

## Guided walkthrough

These require NetworkManager; the capture container does not have it installed, so run them on a desktop or the module 00 VM.

1. Read the current state.

   ```bash
   nmcli general status; nmcli device status
   ```

2. Inspect the active profile.

   ```bash
   nmcli -f connection.id,ipv4.method,ipv4.addresses,ipv4.dns connection show --active
   ```

3. Change DNS on the active profile and reapply.

   ```bash
   sudo nmcli connection modify "$(nmcli -g NAME connection show --active | head -1)" ipv4.dns "1.1.1.1 9.9.9.9"
   sudo nmcli connection up "$(nmcli -g NAME connection show --active | head -1)"
   ```

4. Prove it from the device, not the profile.

   ```bash
   nmcli device show "$(nmcli -g DEVICE device status | sed -n 2p)" | grep IP4.DNS
   ```

## Common mistakes

### Editing files the manager does not read

Cause: an old guide names `/etc/network/interfaces`.

Fix: check what owns the interface: `nmcli device status` or the presence of netplan.

### Two profiles fighting over one device

Cause: both have autoconnect on.

Fix: set `autoconnect no` on the one you do not want.

### DNS set on the profile but not used

Cause: another manager (systemd-resolved) or a higher-priority profile.

Fix: `resolvectl status`, and check `nmcli device show` rather than the profile.

### Changes lost after reboot

Cause: `nmcli connection modify` was not followed by `up`, or the profile is not autoconnect.

Fix: reapply and confirm autoconnect.

## Security notes

- Profiles can store Wi-Fi keys and VPN secrets; the system-connections directory is root-only for a reason.
- A profile with `ipv4.method auto` accepts whatever a server offers, including DNS.
- `nmcli connection export` writes secrets in clear text to a file.
- Connection sharing turns a laptop into a router; check it is not left on.

## Who uses this

- System administrators: desktop fleets and some servers.
- DevOps engineers: provisioning via cloud-init and nmcli.
- Network engineers: interface configuration.
- Security practitioners: rogue profiles and DNS hijack.
- Support staff: "the interface has no address" is a profile question.

## Debian and RHEL differences

| Item | Debian family | RHEL family |
|---|---|---|
| Default manager | NetworkManager on desktop | NetworkManager everywhere |
| Server alternative | netplan or ifupdown | none, NetworkManager |
| Key file path | same | same |

## Exercises

**Beginner.** Show every device, its state and the profile in use.

**Intermediate.** Create a static profile for a spare interface and prove the address with `nmcli device show`.

**Challenge.** A server has an address in the profile but none on the device. Write the diagnostic order using four `nmcli` commands and state what each would rule out.

## Knowledge check

1. What is the difference between a connection and a device?
2. Where are profiles stored?
3. Which command shows effective addresses?
4. What does `ipv4.method auto` mean?
5. Why can editing an interfaces file do nothing?

## Summary and further reading

NetworkManager owns profiles, not interfaces; the kernel owns the result. Read `device show` for truth, modify profiles for permanence, and know which manager is in charge before editing anything.

- `man 1 nmcli`, `man 5 NetworkManager.conf`
- `man 5 nm-settings`

## Navigation

Previous: [tcpdump](14-tcpdump.md)
Next: [netplan and systemd-networkd](16-netplan-systemd-networkd.md)
Module: [Module 09 overview](README.md)
