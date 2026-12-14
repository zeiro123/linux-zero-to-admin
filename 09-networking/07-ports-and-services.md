---
title: Ports and services
module: 09
lesson: 07
difficulty: beginner
time: 20 minutes
prerequisites: [09-06]
---

# Ports and services

| | |
|---|---|
| Difficulty | Beginner |
| Estimated time | 20 minutes |
| Prerequisites | Lesson 09.06 |

## What you will be able to do

- Explain what a port is and how a socket is identified.
- Distinguish listening, established and ephemeral ports.
- Find which service owns a port and which ports a service uses.
- Read `/etc/services` and know why it is not authoritative.

## Why it matters

A port is where an IP address meets a process. "The port is open" and "something is listening" are different claims, and only the socket table tells you which process holds it.

## In plain language

A socket is an address plus a port plus a protocol. Servers listen on a port; clients use a random high port for their side of the conversation.

## Technically

| Range | Name | Notes |
|---|---|---|
| 0-1023 | Well known | Binding needs privilege or a capability |
| 1024-49151 | Registered | Conventional assignments |
| 49152-65535 | Ephemeral | Client source ports |

A connection is a four-tuple: source IP, source port, destination IP, destination port. Two clients to the same server port differ by source port.

`/etc/services` maps names to numbers for humans and legacy tools; nothing enforces it. Applications bind whatever number they are told.

## Diagram

```mermaid
flowchart LR
    C["client 10.0.1.1:56436"] --> S["server 10.0.1.254:8080"]
    S --> P[process listening on 8080]
```

One listening socket, many connections distinguished by the client side.

## Commands

### Names to numbers

```bash
grep -E '^(ssh|https|domain|mysql)\s' /etc/services
```

```text
ssh		22/tcp				# SSH Remote Login Protocol
domain		53/tcp				# Domain Name Server
https		443/tcp				# http protocol over TLS/SSL
https		443/udp				# HTTP/3
mysql		3306/tcp
```

Line by line: the file lists both tcp and udp where both exist, and HTTPS now has a UDP entry for HTTP/3. This is documentation, not configuration.

### Who is listening

```bash
ss -tuln
```

Line by line: `-t` TCP, `-u` UDP, `-l` listening, `-n` numeric. Add `-p` to see the process, which needs privilege for sockets owned by other users.

## Files and configuration

| Path | Purpose |
|---|---|
| `/etc/services` | Name to number mapping |
| `ss -p` | Owning process per socket |
| `/proc/net/tcp`, `/proc/net/udp` | Raw tables |
| `net.ipv4.ip_local_port_range` | Ephemeral range |

## Guided walkthrough

1. List listening sockets with processes.

   ```bash
   sudo ss -tulpn | head -8
   ```

2. Start a listener and identify it.

   ```bash
   python3 -m http.server 8000 >/dev/null 2>&1 & sleep 1; ss -tlnp | grep 8000
   ```

3. Connect and watch the pair.

   ```bash
   curl -sS -o /dev/null http://127.0.0.1:8000/; ss -tan | head -4
   ```

4. Count sockets by state.

   ```bash
   ss -s | head -5
   ```

## Common mistakes

### "Port open" assumed from a config file

Cause: the service is configured to listen.

Fix: check `ss -tlnp`. Configuration is intent; the socket table is fact.

### Binding to `0.0.0.0` unintentionally

Cause: it is the default in many frameworks.

Fix: bind to the specific address. `0.0.0.0` is every interface, including ones you forgot.

### Port conflict on restart

Cause: the old process is still holding the socket.

Fix: `ss -tlnp | grep PORT`, then stop the right process; `SO_REUSEADDR` explains TIME-WAIT cases.

### Assuming the service name implies the port

Cause: `/etc/services` says 80 for http.

Fix: applications can bind anything; read the configuration.

## Security notes

- Every listening socket is an attack surface; `ss -tulpn` is the inventory.
- Binding below 1024 needs privilege; capabilities (lesson 05.10) are the safer way.
- A port allowed through the firewall but not listening is harmless; a port listening and allowed is the exposure.
- Non-standard ports are not security, only obscurity.

## Who uses this

- System administrators: service inventory.
- DevOps engineers: container port mapping.
- Network engineers: firewall rule planning.
- Security practitioners: exposure and scanning.
- Support staff: "is it listening" is two commands.

## Debian and RHEL differences

| Item | Debian family | RHEL family |
|---|---|---|
| `ss` | iproute2 | iproute2 |
| `netstat` | net-tools, optional | net-tools, optional |
| Firewall service names | `ufw` profiles | `firewalld` services |

## Exercises

**Beginner.** List every listening TCP port and the process behind each.

**Intermediate.** Start a listener, connect to it, and show the four-tuple for both sides.

**Challenge.** A service must be reachable only from one subnet. Name the two layers where you could enforce that and the trade-off of each.

## Knowledge check

1. What identifies a connection uniquely?
2. What are ephemeral ports for?
3. Why does binding to a low port need privilege?
4. Is `/etc/services` authoritative?
5. What does `ss -tlnp` show?

## Summary and further reading

Ports connect addresses to processes, and the socket table is the truth. Read it with `ss`, and remember that a name in `/etc/services` binds nothing.

- `man 8 ss`, `man 5 services`
- `man 7 socket`

## Navigation

Previous: [ARP, ICMP, TCP and UDP](06-arp-icmp-tcp-udp.md)
Next: [Routing and NAT](08-routing-and-nat.md)
Module: [Module 09 overview](README.md)
