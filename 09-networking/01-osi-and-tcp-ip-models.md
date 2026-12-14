---
title: The OSI and TCP/IP models
module: 09
lesson: 01
difficulty: beginner
time: 20 minutes
prerequisites: [08-15]
---

# The OSI and TCP/IP models

| | |
|---|---|
| Difficulty | Beginner |
| Estimated time | 20 minutes |
| Prerequisites | Module 08 |

## What you will be able to do

- Name the layers of both models and what each is responsible for.
- Place every tool in this module on the correct layer.
- Explain encapsulation and why a header is added at each step.
- Use the layer model to decide where to look when something fails.

## Why it matters

"The network is down" is not a diagnosis. The layer model turns it into a question with an answer: is the link up, is there an address, is there a route, does the name resolve, does the port answer, does the application respond?

Every troubleshooting lesson in this module is a layer check in order.

## In plain language

Networking is built in layers, each one solving a problem and handing the result down. The cable carries bits, Ethernet frames them for one link, IP addresses them across links, TCP keeps conversations reliable, and HTTP makes a request.

## Technically

| OSI | TCP/IP | Job | Linux tools |
|---|---|---|---|
| 1 Physical | Link | Bits on a medium | `ethtool`, `ip link` |
| 2 Data link | Link | Frames on one segment, MAC | `ip neigh`, `arp` |
| 3 Network | Internet | Addressing and routing | `ip addr`, `ip route` |
| 4 Transport | Transport | Ports, reliability | `ss`, `nftables` |
| 5-7 Session, presentation, application | Application | Conversation, format, semantics | `curl`, `dig`, `openssl` |

Linux implements layers 1 and 2 in the driver, 3 and 4 in the kernel, and 5 to 7 in user space. That is why `tcpdump` can see everything below the application and why `ss` shows sockets but not what the application does with them.

## Diagram

```mermaid
flowchart TD
    A[HTTP request] --> T[TCP segment]
    T --> I[IP packet]
    I --> E[Ethernet frame]
    E --> W[Bits on the wire]
    W --> R[Receiver strips headers in reverse]
```

Each layer wraps the one above it.

## Commands

### Where you are

```bash
ip -brief addr
ip -brief link | head -3
```

```text
lo               UNKNOWN        127.0.0.1/8 ::1/128
eth0@if658       UP             172.17.0.2/16
lo               UNKNOWN        00:00:00:00:00:00 <LOOPBACK,UP,LOWER_UP>
eth0@if658       UP             42:de:81:fc:47:f2 <BROADCAST,MULTICAST,UP,LOWER_UP>
```

Line by line: the first command is layer 3 (addresses), the second is layer 2 (MAC addresses). `@if658` means the interface is a veth peer and 658 is the peer's index in another namespace, which is itself a reminder that containers are namespaces, not machines.

## Files and configuration

| Path | Layer |
|---|---|
| `/sys/class/net/<if>/address` | Layer 2 MAC |
| `/etc/hosts`, `/etc/resolv.conf` | Application, name resolution |
| Routing table (`ip route`) | Layer 3 |
| `/proc/net/tcp` | Layer 4 sockets |
| `/etc/services` | Port names |

## Guided walkthrough

1. List interfaces with addresses and links.

   ```bash
   ip -brief link; ip -brief addr
   ```

2. Show the route that a layer 3 decision makes.

   ```bash
   ip route get 1.1.1.1
   ```

3. Show a layer 4 socket.

   ```bash
   ss -tan | head -3
   ```

4. Map each output to a layer and write one sentence for each.

## Common mistakes

### Debugging at layer 7 when the link is down

Cause: the application error is the visible one.

Fix: work upwards. Lesson 09.18 gives the method.

### Treating OSI as a strict implementation

Cause: textbooks present seven clean layers.

Fix: TCP/IP collapses 5 to 7; Linux does not have a "presentation layer". The model is a diagnostic aid, not a code structure.

### Assuming a ping reply means the service works

Cause: it is the obvious test.

Fix: ICMP tests layer 3. A port test needs `ss`, `nc` or `curl`.

## Security notes

- Every layer is an attack surface: ARP spoofing at 2, routing at 3, port scanning at 4, HTTP at 7.
- Filtering belongs in both layers 3 and 4 (`nftables`) and layer 7 (proxies, application auth).
- Capturing at layer 2 sees everything that reaches the interface, which is why capture access is privileged.
- Encryption sits between 4 and 7 (TLS); it protects payload, not headers.

## Who uses this

- System administrators: the diagnostic frame.
- DevOps engineers: containers, services and ports.
- Network engineers: daily vocabulary.
- Security practitioners: where attacks happen.
- Support staff: turning "it is down" into a layer.

## Debian and RHEL differences

| Item | Debian family | RHEL family |
|---|---|---|
| `ip` | `iproute2` | `iproute2` |
| `ethtool` | `ethtool` | `ethtool` |
| Legacy tools | `net-tools` optional | `net-tools` optional |

## Exercises

**Beginner.** Name the layer for `ip addr`, `ss`, `dig` and `curl`.

**Intermediate.** Explain what a switch does that a hub does not, using layers 2 and 1.

**Challenge.** An application cannot reach a database. Write the layer-by-layer checks in order, naming one command per layer.

## Knowledge check

1. Which layer carries MAC addresses?
2. Which layer carries IP addresses?
3. What does encapsulation add at each layer?
4. Why does Linux have no presentation layer?
5. What does `@if658` tell you?

## Summary and further reading

Four working layers, five tools, one diagnostic order. Use the model to choose what to test next, not to draw diagrams.

- `man 7 network`, `man 8 ip`
- `man 7 packet`

## Navigation

Previous: [Module 08 overview](../08-storage/README.md)
Next: [MAC addresses and Ethernet](02-mac-addresses-and-ethernet.md)
Module: [Module 09 overview](README.md)
