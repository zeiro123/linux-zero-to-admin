---
title: IPv4 addressing
module: 09
lesson: 03
difficulty: beginner
time: 25 minutes
prerequisites: [09-02]
---

# IPv4 addressing

| | |
|---|---|
| Difficulty | Beginner |
| Estimated time | 25 minutes |
| Prerequisites | Lesson 09.02 |

## What you will be able to do

- Read an IPv4 address and its mask, and identify the network and host parts.
- Name the private ranges and the special addresses that behave unusually.
- Explain loopback and why `127.0.0.1` is not "your computer's address".
- Recognise the legacy class system and why it no longer decides anything.

## Why it matters

Every configuration decision in this module assumes you can look at `192.168.10.37/26` and say which network it is on, which addresses are usable, and whether two hosts can talk directly.

## In plain language

An IPv4 address is 32 bits, written as four decimal numbers. The mask says which bits identify the network and which identify the host.

Hosts on the same network talk directly; hosts on different networks need a router.

## Technically

`192.168.10.37/26`: the first 26 bits are network, the last 6 are host. The mask is `255.255.255.192`, giving 64 addresses, of which 62 are usable (network and broadcast are reserved).

Special ranges:

| Range | Purpose |
|---|---|
| `10.0.0.0/8`, `172.16.0.0/12`, `192.168.0.0/16` | Private, not routed on the internet |
| `127.0.0.0/8` | Loopback |
| `169.254.0.0/16` | Link-local, used when DHCP fails |
| `0.0.0.0` | Unspecified, or "any" in a socket |
| `255.255.255.255` | Limited broadcast |
| `100.64.0.0/10` | Carrier-grade NAT (RFC 6598) |
| `224.0.0.0/4` | Multicast |

The class system (A, B, C) was replaced by CIDR; tools still label `192.x` as class C for historical reasons.

## Diagram

```mermaid
flowchart LR
    A["192.168.10.37/26"] --> N["network 192.168.10.0"]
    A --> H["host part 37"]
    N --> U["usable 192.168.10.1 - .62"]
    N --> B["broadcast .63"]
```

The mask draws the line between network and host.

## Commands

### Your own addresses

```bash
ip -brief addr
```

```text
lo               UNKNOWN        127.0.0.1/8 ::1/128
eth0@if658       UP             172.17.0.2/16
```

Line by line: `127.0.0.1/8` is the loopback address with the whole `127.0.0.0/8` reserved; `172.17.0.2/16` is a private address in the `172.16.0.0/12` block, with a `/16` mask that puts 65,534 addresses on one segment.

### What the mask implies

```bash
ipcalc -n -b 192.168.10.37/26 | head -10
```

```text
Address:   192.168.10.37
Netmask:   255.255.255.192 = 26
Wildcard:  0.0.0.63
Network:   192.168.10.0/26
HostMin:   192.168.10.1
HostMax:   192.168.10.62
Broadcast: 192.168.10.63
Hosts/Net: 62                    Class C, Private Internet
```

Line by line: `ipcalc` derives the network, the usable range and the broadcast from address and prefix, and prints the class label as a historical note. The `62` hosts figure is why `/26` is a common choice for a small office.

## Files and configuration

| Item | Purpose |
|---|---|
| `ip addr add 10.0.0.5/24 dev eth0` | Set an address |
| `ip -brief addr` | Read them |
| `ipcalc` | Subnet arithmetic |
| `/etc/hosts` | Static name mapping |
| `sysctl net.ipv4.ip_forward` | Whether the host routes |

## Guided walkthrough

1. Identify the network of your own address.

   ```bash
   ip -brief addr show dev eth0; ipcalc -n "$(ip -brief addr show dev eth0 | awk '{print $3}' | head -1)" | head -5
   ```

2. List the special addresses you should never assign.

   Write the private ranges from the table above, then check with `ipcalc -n 172.20.5.4/12 | head -4`.

3. Prove loopback is separate from your interface.

   ```bash
   ip -brief addr show lo; ss -tln | head -3
   ```

4. Test the link-local case: bring an interface up without DHCP in a VM and watch for a `169.254.x.x` address.

## Common mistakes

### Two hosts on the same switch cannot ping

Cause: the masks differ, so each thinks the other is remote.

Fix: compare `ip addr` on both, including the prefix length.

### Using `.0` or `.255` as a host address

Cause: they look like ordinary numbers.

Fix: with a `/24` they are network and broadcast. With other masks the boundaries move; always compute.

### Assuming `127.0.0.1` is the host's LAN address

Cause: services bound to it work locally.

Fix: it is loopback only. A service bound to `127.0.0.1` is unreachable from the network, which is sometimes exactly what you want.

### `169.254.x.x` address and "no internet"

Cause: DHCP did not answer.

Fix: that address is a symptom. Check the DHCP server and the link.

## Security notes

- Private ranges are not protected by being private; they are only unroutable on the public internet.
- Overlapping private ranges across a VPN are a classic merge failure.
- Bind services to specific addresses: `0.0.0.0` exposes them on every interface.
- Address-based trust is fragile; anything can spoof a source address on a flat network.

## Who uses this

- System administrators: addressing and subnet planning.
- DevOps engineers: container and overlay networks.
- Network engineers: the core skill.
- Security practitioners: segmentation and exposure.
- Support staff: "is it on the same network" is the first question.

## Debian and RHEL differences

| Item | Debian family | RHEL family |
|---|---|---|
| `ipcalc` | package | package |
| Default DHCP fallback | link-local | link-local |
| `ifconfig` | net-tools, optional | net-tools, optional |

## Exercises

**Beginner.** Write your host's address, mask, network and broadcast.

**Intermediate.** Convert `172.20.5.4/12` to its network and usable range.

**Challenge.** Plan addressing for three sites that must not overlap and must each support 200 hosts, and state the prefix you would use and why.

## Knowledge check

1. How many bits is an IPv4 address?
2. What are the three private ranges?
3. What does `/26` mean?
4. What is `127.0.0.1`?
5. What does a `169.254.x.x` address indicate?

## Summary and further reading

Address plus mask gives network, hosts and broadcast. Learn the private ranges, respect the reserved addresses, and always compute rather than assume where the boundaries are.

- `man 7 ip`, `man 1 ipcalc`
- `man 5 hosts`

## Navigation

Previous: [MAC addresses and Ethernet](02-mac-addresses-and-ethernet.md)
Next: [CIDR and subnetting with worked examples](04-cidr-and-subnetting-worked-examples.md)
Module: [Module 09 overview](README.md)
