---
title: ip and ss
module: 09
lesson: 12
difficulty: intermediate
time: 25 minutes
prerequisites: [09-11]
---

# ip and ss

| | |
|---|---|
| Difficulty | Intermediate |
| Estimated time | 25 minutes |
| Prerequisites | Lesson 09.11 |

## What you will be able to do

- Use the `ip` object model instead of memorising commands.
- Read `ss` filters and states for a specific question.
- Replace `ifconfig`, `route` and `netstat` mappings without guessing.
- Know where runtime `ip` changes end and persistent configuration begins.

## Why it matters

`ip` and `ss` are the tools the kernel's own documentation uses, and every modern guide assumes them. But the older tools still appear in scripts, and knowing the mapping is what lets you read either.

## In plain language

`ip` works on objects: link, address, route, neighbour, rule. `ss` lists sockets and can filter by almost anything.

Both act on the running kernel, not on configuration files.

## Technically

`ip OBJECT COMMAND`. Links are layer 2, addresses layer 3, routes the forwarding table, neighbours the ARP/NDP cache.

`ss` filters with expressions: `state`, `sport`, `dport`, `dst`, `src`. Without a filter it lists everything, which is rarely what you want.

Nothing set with `ip` survives a reboot unless a manager writes it.

## Diagram

```mermaid
flowchart LR
    IP["ip"] --> L[link, layer 2]
    IP --> A[address, layer 3]
    IP --> R[route]
    S["ss"] --> K[socket table]
```

One tool for the kernel's network state, one for its sockets.

## Commands

### The socket table with a question

```bash
ss -tan
```

```text
State     Recv-Q Send-Q Local Address:Port Peer Address:Port
TIME-WAIT 0      0         172.17.0.2:54772   91.189.91.83:80
TIME-WAIT 0      0         172.17.0.2:47392 185.125.190.82:80
```

Line by line: both rows are closed connections to port 80, held for the timeout. On a server you would filter: `ss -tan state established '( sport = :443 )'` shows only live HTTPS connections.

### The routing decision

```bash
ip route get 1.1.1.1
```

```text
1.1.1.1 via 172.17.0.1 dev eth0 src 172.17.0.2 uid 0
```

Line by line: gateway, device and source address for that destination, which is the single most useful diagnostic in the toolkit.

## Files and configuration

| Old | New |
|---|---|
| `ifconfig` | `ip addr`, `ip link` |
| `route -n` | `ip route` |
| `netstat -tuln` | `ss -tuln` |
| `arp -a` | `ip neigh` |
| `ip link set up` | runtime only |

## Guided walkthrough

1. Discover the object model.

   ```bash
   ip help | head -12
   ```

2. Filter sockets by something you care about.

   ```bash
   ss -tan state established | head -5; ss -s | head -4
   ```

3. Change something at runtime and see it disappear.

   ```bash
   sudo ip addr add 10.99.0.1/24 dev lo; ip -brief addr show lo; sudo ip addr del 10.99.0.1/24 dev lo
   ```

4. Find where persistence lives on your distribution.

   ```bash
   command -v nmcli netplan; ls /etc/netplan 2>/dev/null
   ```

## Common mistakes

### Changes with `ip` lost at reboot

Cause: it worked in the session.

Fix: `ip` is runtime. Persist through the manager: NetworkManager, netplan or networkd.

### `ss -p` shows no process

Cause: sockets owned by other users.

Fix: run as root; it is a privilege question, not a bug.

### Reading `ss` output without a filter

Cause: it is the default.

Fix: filter by state, port or peer; the full list is noise.

### Mixing `ip` and legacy tools on one host

Cause: old scripts.

Fix: both read the same kernel state; only the output differs. Migrate the scripts.

## Security notes

- `ss -p` reveals which process owns a socket, which is the fastest way to attribute an unexpected listener.
- Runtime changes are invisible in configuration management; an auditor comparing files will miss a live route.
- `ip rule` supports policy routing, which can silently redirect traffic; check `ip rule` during investigations.
- `ss -i` shows TCP internals including retransmissions, useful for latency questions.

## Who uses this

- System administrators: daily diagnostics.
- DevOps engineers: container network inspection.
- Network engineers: routes and neighbours.
- Security practitioners: socket attribution.
- Support staff: mapping old commands to new.

## Debian and RHEL differences

| Item | Debian family | RHEL family |
|---|---|---|
| `ip`, `ss` | iproute2 | iproute2 |
| Persistence | netplan or NetworkManager | NetworkManager |
| Legacy tools | `net-tools` | `net-tools` |

## Exercises

**Beginner.** Translate `netstat -tuln` into an `ss` command and run both if available.

**Intermediate.** Add a temporary address, prove it, remove it, and explain why it would not survive a reboot.

**Challenge.** A host has an unexpected listening socket. Write the commands to identify the process, the executable and the service it belongs to.

## Knowledge check

1. What objects does `ip` operate on?
2. What does `ip route get` show?
3. What replaced `ifconfig`?
4. Why does `ss -p` need privilege?
5. Do `ip` changes persist?

## Summary and further reading

`ip` for links, addresses, routes and neighbours; `ss` for sockets. Both read live kernel state, so persistence is always somebody else's job.

- `man 8 ip`, `man 8 ss`, `man 8 ip-route`
- `man 7 netlink`

## Navigation

Previous: [/etc/hosts, /etc/resolv.conf and nsswitch](11-hosts-resolv-conf-and-nsswitch.md)
Next: [ping, traceroute, mtr, dig and curl](13-ping-traceroute-mtr-dig-curl.md)
Module: [Module 09 overview](README.md)
