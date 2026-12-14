---
title: MAC addresses and Ethernet
module: 09
lesson: 02
difficulty: beginner
time: 20 minutes
prerequisites: [09-01]
---

# MAC addresses and Ethernet

| | |
|---|---|
| Difficulty | Beginner |
| Estimated time | 20 minutes |
| Prerequisites | Lesson 09.01 |

## What you will be able to do

- Read a MAC address and explain its parts.
- Describe what a broadcast domain is and what ends it.
- Explain how ARP maps an IP address to a MAC on the local segment.
- Recognise when a problem is layer 2 rather than layer 3.

## Why it matters

IP addresses tell packets where to go globally; MAC addresses move a frame across one segment. When two hosts are on the same subnet, delivery is by MAC, and a stale or wrong ARP entry produces symptoms that look exactly like routing problems.

## In plain language

Ethernet frames are delivered by hardware address. Before a host can send a packet to a neighbour, it must discover the neighbour's MAC, which is what ARP does.

## Technically

A MAC is 48 bits, written as six octets: `42:de:81:fc:47:f2`. The first three octets are the organisation identifier, the last three are assigned by the vendor. Broadcast is `ff:ff:ff:ff:ff:ff`.

A broadcast domain is the set of ports that receive a broadcast; switches extend it, routers and VLANs end it. ARP resolves IPv4 to MAC within a domain; IPv6 uses Neighbour Discovery, which works over ICMPv6 multicast.

## Diagram

```mermaid
flowchart LR
    H[Host 10.0.1.1] --> A{ARP: who has 10.0.1.254?}
    A --> B[Broadcast to ff:ff:ff:ff:ff:ff]
    B --> R[Router replies with its MAC]
    R --> C[Frame sent to that MAC]
```

IP decides the destination; ARP finds the hardware address for the next hop.

## Commands

### Reading MACs

```bash
ip -brief link
```

```text
lo               UNKNOWN        00:00:00:00:00:00 <LOOPBACK,UP,LOWER_UP>
eth0@if658       UP             42:de:81:fc:47:f2 <BROADCAST,MULTICAST,UP,LOWER_UP>
```

Line by line: `lo` has an all-zero MAC because it is virtual; `eth0` shows the address the kernel uses for that interface, and flags after it are layer 2 capabilities.

### The neighbour table

```bash
ip neigh
```

```text
10.0.1.254 dev v1 lladdr f6:c2:1b:f3:20:f3 REACHABLE
```

Line by line: this is the ARP cache, populated by a successful exchange. `REACHABLE` means the entry was confirmed recently; `STALE` means it is still usable but needs confirming before reuse.

## Files and configuration

| Path | Purpose |
|---|---|
| `/sys/class/net/<if>/address` | Current MAC |
| `/proc/net/arp` | ARP cache, legacy view |
| `ip neigh show` | ARP and NDP entries |
| `ethtool -S <if>` | Frame counters and errors |

## Guided walkthrough

1. Read your own MAC and flags.

   ```bash
   ip link show dev eth0 | head -2
   ```

2. Watch the neighbour table populate.

   ```bash
   ping -c 1 -W 1 1.1.1.1 >/dev/null; ip neigh
   ```

3. In a two-VM lab, ping the other host and watch ARP with tcpdump.

   ```bash
   sudo tcpdump -i eth0 -nn -c 4 arp
   ```

4. Compare a MAC on the same subnet with one used for a remote destination: both are the next hop's MAC, never the final host's.

## Common mistakes

### Expecting frames to carry the final destination MAC

Cause: the packet's IP is the final host.

Fix: on a routed hop, the frame's destination MAC is the gateway's.

### Stale ARP after a hardware swap

Cause: a replaced NIC or failed-over router keeps the old entry.

Fix: entries expire; `ip neigh flush dev eth0` forces a refresh.

### Two hosts with the same MAC

Cause: cloned VMs or a misconfigured bridge.

Fix: symptoms are intermittent loss. Check with `ip link` and switch MAC tables.

## Security notes

- ARP has no authentication. ARP spoofing lets an attacker on the segment impersonate the gateway; detection is duplicate-MAC alerts and dynamic ARP inspection on managed switches.
- MAC addresses are visible to anyone on the segment and are not a security credential, despite the name "MAC filtering".
- Promiscuous mode lets an interface accept all frames; that is what `tcpdump` uses and why it needs privilege.
- VLANs separate broadcast domains; they are not encryption.

## Who uses this

- System administrators: duplicate addresses and stale entries.
- DevOps engineers: virtual interfaces and bridges.
- Network engineers: switching, VLANs, storm control.
- Security practitioners: ARP spoofing and layer 2 attacks.
- Support staff: "same subnet but cannot ping" starts here.

## Debian and RHEL differences

| Item | Debian family | RHEL family |
|---|---|---|
| `ip neigh` | iproute2 | iproute2 |
| `arp` | net-tools, optional | net-tools, optional |
| `ethtool` | package | package |

## Exercises

**Beginner.** Read the MAC of your main interface and say which half is the vendor part.

**Intermediate.** Explain why the destination MAC for traffic to the internet is the router's, not the server's.

**Challenge.** A host on the same subnet cannot reach its gateway while other hosts can. Write the layer 2 checks in order and what each would prove.

## Knowledge check

1. How many bits is a MAC address?
2. What is the broadcast MAC?
3. What does ARP resolve?
4. What ends a broadcast domain?
5. What does a `REACHABLE` neighbour entry mean?

## Summary and further reading

MAC addresses deliver frames across one segment, and ARP finds them. When the two hosts are on the same subnet, a failure is often layer 2, not routing.

- `man 7 arp`, `man 8 ip-neighbour`
- `man 8 ethtool`

## Navigation

Previous: [The OSI and TCP/IP models](01-osi-and-tcp-ip-models.md)
Next: [IPv4 addressing](03-ipv4-addressing.md)
Module: [Module 09 overview](README.md)
