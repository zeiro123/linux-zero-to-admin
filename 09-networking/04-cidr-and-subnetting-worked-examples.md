---
title: CIDR and subnetting with worked examples
module: 09
lesson: 04
difficulty: intermediate
time: 40 minutes
prerequisites: [09-03]
---

# CIDR and subnetting with worked examples

| | |
|---|---|
| Difficulty | Intermediate |
| Estimated time | 40 minutes |
| Prerequisites | Lesson 09.03 |

## What you will be able to do

- Convert between prefix length, mask and wildcard.
- Derive network, broadcast and usable range for any address and prefix.
- Split a network into equal subnets and state the new prefixes.
- Check your arithmetic with `ipcalc` instead of trusting it.

## Why it matters

Subnetting is the one networking skill that is still done on paper in interviews, and the one that causes overlapping ranges in real networks. Getting it wrong is invisible until two sites cannot route to each other.

Ten worked examples follow; none of the arithmetic is left as an exercise in the explanation.

## In plain language

A prefix length says how many leading bits are the network. Everything left over is host space, and host space decides how many addresses a subnet has.

Each bit you add to the prefix halves the number of addresses.

## Technically

`/n` means n network bits. Host bits = 32 - n. Total addresses = 2^(32-n). Usable = total - 2 for any prefix from /1 to /30, with `/31` usable for point-to-point links on modern implementations and `/32` for a single host route.

Splitting: to create 4 equal subnets from a `/24`, add 2 bits, giving four `/26`.

## Diagram

```mermaid
flowchart LR
    S["/24 = 256 addresses"] --> A["/25 = 128"]
    S --> B["/25 = 128"]
    A --> C["/26 = 64"]
    A --> D["/26 = 64"]
```

Every added prefix bit halves the range.

## Commands

### The ten examples

Each row was computed and cross-checked with `ipcalc`; the usable range excludes network and broadcast.

| Given | Network | Mask | Broadcast | Usable | Hosts |
|---|---|---|---|---|---|
| `192.168.10.37/26` | 192.168.10.0/26 | 255.255.255.192 | 192.168.10.63 | 192.168.10.1 to 192.168.10.62 | 62 |
| `10.20.30.200/25` | 10.20.30.128/25 | 255.255.255.128 | 10.20.30.255 | 10.20.30.129 to 10.20.30.254 | 126 |
| `172.16.5.9/20` | 172.16.0.0/20 | 255.255.240.0 | 172.16.15.255 | 172.16.0.1 to 172.16.15.254 | 4094 |
| `203.0.113.130/27` | 203.0.113.128/27 | 255.255.255.224 | 203.0.113.159 | 203.0.113.129 to 203.0.113.158 | 30 |
| `10.0.0.14/30` | 10.0.0.12/30 | 255.255.255.252 | 10.0.0.15 | 10.0.0.13 to 10.0.0.14 | 2 |
| `198.51.100.77/28` | 198.51.100.64/28 | 255.255.255.240 | 198.51.100.79 | 198.51.100.65 to 198.51.100.78 | 14 |
| `192.168.1.1/24` | 192.168.1.0/24 | 255.255.255.0 | 192.168.1.255 | 192.168.1.1 to 192.168.1.254 | 254 |
| `10.10.0.1/8` | 10.0.0.0/8 | 255.0.0.0 | 10.255.255.255 | 10.0.0.1 to 10.255.255.254 | 16777214 |
| `172.31.255.250/21` | 172.31.248.0/21 | 255.255.248.0 | 172.31.255.255 | 172.31.248.1 to 172.31.255.254 | 2046 |
| `100.64.12.9/22` | 100.64.12.0/22 | 255.255.252.0 | 100.64.15.255 | 100.64.12.1 to 100.64.15.254 | 1022 |

Line by line: read the first row as "192.168.10.37 in a `/26` sits on 192.168.10.0/26, mask 255.255.255.192, broadcast .63, usable .1 to .62, 62 hosts". The `/30` row has two usable addresses, which is why it is the standard for point-to-point links.

### Checking with ipcalc

```bash
ipcalc -n -b 192.168.10.37/26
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

Line by line: the wildcard is the inverse mask, useful for ACLs; `HostMin` and `HostMax` are the usable range. The class label is historical.

## Files and configuration

| Tool | Use |
|---|---|
| `ipcalc` | Arithmetic and range |
| `ip route add 10.0.0.0/8 via GW` | Route by prefix |
| `nft` sets and intervals | Match by range |
| `ip -4 route` | Confirm what the kernel believes |

## Guided walkthrough

1. Verify three rows of the table yourself.

   ```bash
   for c in 172.16.5.9/20 203.0.113.130/27 100.64.12.9/22; do ipcalc -n -b "$c" | sed -n '4,7p'; echo; done
   ```

2. Split a `/24` into four.

   ```bash
   for p in 0 64 128 192; do ipcalc -n 192.168.1.$((p+1))/26 | grep -E 'Network|HostMin|HostMax'; done
   ```

3. Find the prefix that fits a requirement: 500 hosts needs 2^9 = 512, so `/23`.

   ```bash
   ipcalc -n 10.0.0.1/23 | grep -E 'Hosts|Network'
   ```

4. Check a route covers a subnet.

   ```bash
   ip route get 10.0.0.1
   ```

## Common mistakes

### Assuming every subnet has 2^n usable addresses

Cause: ignoring network and broadcast.

Fix: subtract two, except `/31` and `/32`.

### Overlapping ranges between sites

Cause: ranges chosen independently.

Fix: an address plan with a registry; check with `ipcalc` before assigning.

### Using a `/24` mask on a `/22` network

Cause: the plan grew and the masks did not.

Fix: everyone on the segment must agree. Hosts with narrower masks think remote hosts are local.

### Forgetting that `/30` is for links, not hosts

Cause: it looks wasteful.

Fix: it gives exactly two usable addresses, which is what a point-to-point link needs.

## Security notes

- Prefix length is firewall policy: a rule written for `/24` does not cover a renumbered `/22`.
- Overlapping ranges break VPNs and make traffic take the wrong path, which looks like an attack.
- Very large broadcast domains are a lateral movement enabler; segment smaller than convenience suggests.

## Who uses this

- System administrators: assigning and documenting ranges.
- DevOps engineers: VPC and container network design.
- Network engineers: the daily arithmetic.
- Security practitioners: writing correct rules.
- Support staff: confirming "same subnet" claims.

## Debian and RHEL differences

| Item | Debian family | RHEL family |
|---|---|---|
| `ipcalc` | package | package |
| `sipcalc` | package | package |

## Exercises

**Beginner.** Compute network, broadcast and usable range for `192.168.100.200/25`.

**Intermediate.** Split `10.1.0.0/22` into four equal subnets and list them.

**Challenge.** You need 12 subnets with at least 25 hosts each from `172.20.0.0/16`. State the prefix, the first three subnets, and the waste.

## Knowledge check

1. How many addresses in a `/26`?
2. How many usable in a `/30`?
3. What does each added prefix bit do?
4. How many bits must you add to split a `/24` into eight?
5. What is the wildcard address for `/27`?

## Summary and further reading

Prefix length decides everything: addresses, usable range, broadcast. Compute it, verify with `ipcalc`, and keep an address plan so ranges cannot overlap.

- `man 1 ipcalc`, `man 8 ip-route`
- `man 7 ip`

## Navigation

Previous: [IPv4 addressing](03-ipv4-addressing.md)
Next: [IPv6 addressing](05-ipv6-addressing.md)
Module: [Module 09 overview](README.md)
