---
title: IPv6 addressing
module: 09
lesson: 05
difficulty: intermediate
time: 30 minutes
prerequisites: [09-04]
---

# IPv6 addressing

| | |
|---|---|
| Difficulty | Intermediate |
| Estimated time | 30 minutes |
| Prerequisites | Lesson 09.04 |

## What you will be able to do

- Write and compress an IPv6 address correctly.
- Explain link-local addresses and why they always exist.
- Describe how a host gets an address without DHCP (SLAAC).
- Read an IPv6 address list and say which addresses are usable from where.

## Why it matters

IPv6 is present on every modern Linux host even when nobody configured it: every interface brings up a link-local address automatically. Ignoring that means missing rules, missing monitoring and services exposed on a protocol you did not plan.

## In plain language

IPv6 addresses are 128 bits written in hexadecimal groups. A host configures itself: routers advertise a prefix, and the host builds an address from it.

Link-local addresses work only on the local segment and always start `fe80::`.

## Technically

Eight groups of four hex digits, `2001:0db8:0000:0000:0000:ff00:0042:8329`. Compression rules: leading zeros in a group are dropped, and one run of all-zero groups becomes `::` (only once).

A `/64` is the standard subnet size, leaving 64 bits for hosts. SLAAC builds the interface identifier from the MAC or a privacy extension, and routers advertise prefixes through Router Advertisements over ICMPv6.

Link-local `fe80::/10` is mandatory on every interface and is not routable. Neighbour Discovery replaces ARP.

## Diagram

```mermaid
flowchart LR
    R[Router advertises 2001:db8:1::/64] --> H[Host builds 2001:db8:1:0:xxxx/64]
    H --> L["fe80:: link-local also present"]
    L --> N[NDP resolves neighbours]
```

One interface usually has several IPv6 addresses at once.

## Commands

### What an interface actually has

```bash
ip -brief addr
```

```text
lo               UNKNOWN        127.0.0.1/8 ::1/128
eth0@if658       UP             172.17.0.2/16
```

Line by line: `::1/128` is IPv6 loopback; this interface has no global IPv6 address, which is common in a container. In the router namespace used for the routing lesson, the same command showed `fe80::9010:baff:fed2:ae5a/64` alongside the IPv4 address, which is the link-local address every interface gets automatically.

### Compressing an address

```text
2001:0db8:0000:0000:0000:ff00:0042:8329
2001:db8::ff00:42:8329
```

Line by line: both are the same address. Leading zeros in each group are removed, and the run of three zero groups becomes `::`. Do not use `::` twice in one address; it would be ambiguous.

## Files and configuration

| Item | Purpose |
|---|---|
| `/proc/sys/net/ipv6/conf/all/disable_ipv6` | Per-interface or global disable |
| `accept_ra` | Whether to accept router advertisements |
| `ip -6 addr add .../64` | Manual configuration |
| `ip -6 neigh` | NDP neighbour cache |
| `/etc/gai.conf` | Address selection preference |

## Guided walkthrough

1. Show every IPv6 address on the host.

   ```bash
   ip -6 -brief addr
   ```

2. Check whether a global address exists and where it came from.

   ```bash
   ip -6 addr show scope global | head -6
   ```

3. Look at the link-local and its neighbour cache.

   ```bash
   ip -6 addr show scope link | head -4; ip -6 neigh | head -3
   ```

4. Test reachability over IPv6 where available.

   ```bash
   ping -6 -c 2 -W 2 ::1 2>&1 | tail -2
   ```

## Common mistakes

### Assuming IPv6 is off because nothing was configured

Cause: no global address appeared.

Fix: check for `fe80::`; the stack is active. Firewall rules must cover IPv6 too.

### Writing `::` twice

Cause: it shortened two separate runs.

Fix: one compression per address.

### Copying a `/64` address as `/128`

Cause: some tools print the full form.

Fix: a single host needs its position in the subnet; `/128` makes it a local address only.

### Expecting ARP to show IPv6 neighbours

Cause: the tool worked for IPv4.

Fix: `ip -6 neigh`; ARP is IPv4 only, NDP is IPv6.

## Security notes

- An IPv6 stack with no firewall is an exposure; rules written only for `ip` (IPv4) leave `ip6` open.
- Privacy extensions change the interface identifier over time, which limits tracking but complicates logging.
- Router advertisements are unauthenticated by default; a rogue RA can change a host's default route. Managed switches offer RA guard.
- Link-local addresses are reachable from the segment even with no global addressing, which is often forgotten in hardening.

## Who uses this

- System administrators: dual-stack configuration.
- DevOps engineers: container and cloud networking.
- Network engineers: addressing plans and routing.
- Security practitioners: the unfiltered protocol.
- Support staff: "the service works on IPv4 only" is usually a bind address.

## Debian and RHEL differences

| Item | Debian family | RHEL family |
|---|---|---|
| IPv6 default | enabled | enabled |
| `sysctl` path | same | same |
| Privacy extensions | `use_tempaddr` | `use_tempaddr` |

## Exercises

**Beginner.** Compress `2001:0db8:0000:0000:0001:0000:0000:0001` correctly and explain why only one `::` is allowed.

**Intermediate.** Show the link-local address of your interface and explain what it can and cannot reach.

**Challenge.** Design an IPv6 plan for three sites: prefix sizes, how hosts get addresses, and how you would prevent a rogue router advertisement.

## Knowledge check

1. How many bits is an IPv6 address?
2. What does `::` mean and how often may it appear?
3. What is the standard subnet size and why?
4. What address range is link-local?
5. What replaces ARP?

## Summary and further reading

IPv6 is always on: link-local addresses appear without configuration, and SLAAC builds global addresses from router advertisements. Learn the notation, and firewall `ip6` as carefully as `ip`.

- `man 8 ip-address`, `man 7 ipv6`
- `man 8 ping`

## Navigation

Previous: [CIDR and subnetting with worked examples](04-cidr-and-subnetting-worked-examples.md)
Next: [ARP, ICMP, TCP and UDP](06-arp-icmp-tcp-udp.md)
Module: [Module 09 overview](README.md)
