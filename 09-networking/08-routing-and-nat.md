---
title: Routing and NAT
module: 09
lesson: 08
difficulty: intermediate
time: 35 minutes
prerequisites: [09-07]
---

# Routing and NAT

| | |
|---|---|
| Difficulty | Intermediate |
| Estimated time | 35 minutes |
| Prerequisites | Lesson 09.07 |

## What you will be able to do

- Read a routing table and explain longest prefix match.
- Add and remove routes and a default gateway.
- Explain SNAT, DNAT and masquerade with a working example.
- Diagnose "network unreachable" versus "no route to host".

## Why it matters

Routing decides whether a packet leaves the host at all, and NAT decides what the source looks like when it does. Every port forward, every container network and every VPN failure is one of these two.

## In plain language

The routing table is a list of "for this range, send it out this interface to this next hop". The most specific matching range wins.

NAT rewrites addresses: SNAT changes the source, DNAT changes the destination.

## Technically

`ip route` shows prefixes with a device and optional gateway. Longest prefix match: `/32` beats `/24` beats default. `ip route get ADDR` shows the decision for one destination.

SNAT/masquerade rewrites the source address so replies return; DNAT rewrites the destination, which is how port forwarding works. Both are netfilter hooks, configured here with nftables.

## Diagram

```mermaid
flowchart LR
    H["10.0.1.1"] --> R[router 10.0.1.254]
    R -->|DNAT to 10.0.2.1| S["10.0.2.1:8000"]
    S -->|reply| R2[router masquerades source]
    R2 --> H
```

DNAT in, SNAT out: the pair makes a port forward work.

## Commands

### No route, then a route

```bash
ip netns exec ns1 ping -c 1 -W 1 10.0.2.1
```

```text
ping: connect: Network is unreachable
```

Line by line: without a route, the kernel refuses before sending anything. This error is local: the packet never left.

After adding the default route, the same ping returned two replies with an RTT around 0.4 ms, which proves the path and the return path both work.

### The NAT ruleset that made it work

```bash
ip netns exec rtr nft list ruleset
```

```text
table ip nat {
	chain prerouting {
		type nat hook prerouting priority dstnat; policy accept;
		iif "r1" tcp dport 8080 dnat to 10.0.2.1:8000
	}
	chain postrouting {
		type nat hook postrouting priority srcnat; policy accept;
		oif "r2" masquerade
	}
}
```

Line by line: connections arriving on `r1` to port 8080 are rewritten to the server at `10.0.2.1:8000`; replies leaving `r2` get the router's address as source. With those two rules, `curl http://10.0.1.254:8080/` returned `code=200`, and `ss` on the server showed the peer as `10.0.2.254`, the router, which is the proof that masquerade happened.

### The decision for one destination

```bash
ip route get 1.1.1.1
```

```text
1.1.1.1 via 172.17.0.1 dev eth0 src 172.17.0.2 uid 0
```

Line by line: the kernel states the gateway, device and source address it would use. This one command answers most routing questions.

## Files and configuration

| Command | Purpose |
|---|---|
| `ip route` | Show table |
| `ip route add default via GW` | Default route |
| `ip route add 10.0.0.0/8 via GW` | Static route |
| `ip route get ADDR` | Decision for one address |
| `sysctl net.ipv4.ip_forward` | Allow forwarding |
| `nft ... dnat to` / `masquerade` | NAT |

## Guided walkthrough

1. Read your table and the decision for two destinations.

   ```bash
   ip route; ip route get 1.1.1.1; ip route get 172.17.0.1
   ```

2. Check whether forwarding is enabled.

   ```bash
   sysctl net.ipv4.ip_forward
   ```

3. Add a blackhole route and see the error change.

   ```bash
   sudo ip route add blackhole 203.0.113.0/24; ping -c 1 -W 1 203.0.113.9; sudo ip route del blackhole 203.0.113.0/24
   ```

4. Show the NAT counters after a connection.

   ```bash
   sudo nft list ruleset 2>/dev/null | head -6
   ```

## Common mistakes

### "Network unreachable" treated as a remote fault

Cause: the message mentions the network.

Fix: it is generated locally. Check the route first.

### Default gateway on two interfaces

Cause: two DHCP clients.

Fix: one default; the table keeps the lowest metric but behaviour surprises.

### Forwarding enabled for IPv4 only

Cause: `ip_forward` is the IPv4 switch.

Fix: IPv6 uses `net.ipv6.conf.all.forwarding`.

### Masquerade without a matching return path

Cause: SNAT on one interface, no route back.

Fix: check `ip route get` from the far side as well.

## Security notes

- A router with forwarding on and no filter is a bridge between networks you meant to separate.
- DNAT exposes an internal service; pair it with a firewall rule limiting sources.
- Masquerade hides internal addresses from logs on the far side.
- Source routing and redirects (`accept_redirects`) are attack vectors; disable them on routers.

## Who uses this

- System administrators: gateways and port forwards.
- DevOps engineers: container networking and ingress.
- Network engineers: the core of the job.
- Security practitioners: segmentation failures.
- Support staff: "it works locally but not remotely" is often a return route.

## Debian and RHEL differences

| Item | Debian family | RHEL family |
|---|---|---|
| `ip_forward` | `sysctl` | `sysctl` |
| NAT tool | `nftables` | `nftables` (firewalld front end) |
| Persistence | `nft` rules file | `firewalld` |

## Exercises

**Beginner.** Show your default route and the interface it uses.

**Intermediate.** Explain the difference between "network unreachable" and "no route to host", and which is local.

**Challenge.** Build a port forward from one namespace to a service in another, prove it with curl, and explain why the server sees the router's address as the client.

## Knowledge check

1. What wins between a `/24` and a default route?
2. What does `ip route get` answer?
3. What does SNAT change?
4. What does DNAT enable?
5. What must be enabled for a host to route?

## Summary and further reading

Routing is longest prefix match on a table; NAT rewrites addresses at hooks. `ip route get` for decisions, `nft list ruleset` for rewrites, and forwarding must be enabled to route at all.

- `man 8 ip-route`, `man 8 nft`
- `man 5 nft`

## Navigation

Previous: [Ports and services](07-ports-and-services.md)
Next: [DNS concepts](09-dns-concepts.md)
Module: [Module 09 overview](README.md)
