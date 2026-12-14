---
title: ARP, ICMP, TCP and UDP
module: 09
lesson: 06
difficulty: intermediate
time: 30 minutes
prerequisites: [09-05]
---

# ARP, ICMP, TCP and UDP

| | |
|---|---|
| Difficulty | Intermediate |
| Estimated time | 30 minutes |
| Prerequisites | Lesson 09.05 |

## What you will be able to do

- Read a TCP handshake in a packet capture.
- Explain sequence and acknowledgement numbers and connection states.
- State what UDP gives up and who needs that trade.
- Read ICMP messages and recognise the ones that mean something is filtered.

## Why it matters

A packet capture is the only ground truth in networking: it shows what actually crossed the wire. Reading a handshake turns "the service is slow" into "SYN retransmissions, so the server is not answering" in seconds.

## In plain language

TCP opens a conversation with three messages, numbers every byte, and closes politely. UDP sends datagrams with no conversation at all. ICMP carries control messages: unreachable, time exceeded, echo.

## Technically

TCP handshake: client sends SYN with an initial sequence number; server replies SYN-ACK with its own sequence number and an acknowledgement; client sends ACK. Data follows. States: `SYN-SENT`, `SYN-RECV`, `ESTABLISHED`, `FIN-WAIT`, `TIME-WAIT`, `CLOSE-WAIT`.

UDP has no handshake, no ordering, no retransmission; DNS, DHCP, NTP and many real-time protocols use it and handle reliability themselves if they need it.

ICMP types that matter: 0 echo reply, 3 destination unreachable (with codes for network, host, port, fragmentation needed), 8 echo request, 11 time exceeded.

## Diagram

```mermaid
sequenceDiagram
    participant C as Client
    participant S as Server
    C->>S: SYN seq=440473267
    S->>C: SYN-ACK seq=3947401194 ack=440473268
    C->>S: ACK
    Note over C,S: ESTABLISHED
```

Three packets, then data.

## Commands

### The handshake, captured

```bash
ip netns exec rtr tcpdump -i r1 -nn -c 3 'tcp port 8080'
```

```text
07:09:12.753902 IP 10.0.1.1.56436 > 10.0.1.254.8080: Flags [S], seq 440473267, win 64240, options [mss 1460,sackOK,TS
07:09:12.753943 IP 10.0.1.254.8080 > 10.0.1.1.56436: Flags [S.], seq 3947401194, ack 440473268, win 65160, options [mss
07:09:12.753953 IP 10.0.1.1.56436 > 10.0.1.254.8080: Flags [.], ack 1, win 63, options [nop,nop,TS val 1481687491 ecr
```

Line by line: `[S]` is SYN, `[S.]` is SYN-ACK, `[.]` is a bare ACK. The client's initial sequence number is 440473267 and the server acknowledges it as 440473268, one more, because SYN consumes a sequence number. `mss 1460` advertises the largest segment the sender will accept, which is where MTU problems show up. The third line's `ack 1` is relative numbering, tcpdump's default convenience.

### ICMP, captured

```bash
ip netns exec rtr tcpdump -i r1 -nn -c 4 icmp
```

```text
07:09:04.677828 IP 10.0.1.1 > 10.0.2.1: ICMP echo request, id 2626, seq 1, length 64
07:09:04.677863 IP 10.0.2.1 > 10.0.1.1: ICMP echo reply, id 2626, seq 1, length 64
```

Line by line: request and reply, matched by `id` and `seq`. When only requests appear and no replies, the destination is not answering or a filter drops the reply; when `ICMP ... unreachable` appears, something on the path is actively refusing.

### Connection states

```bash
ss -tan
```

```text
State     Recv-Q Send-Q Local Address:Port Peer Address:Port
LISTEN    0      5           10.0.2.1:8000      0.0.0.0:*
ESTAB     0      0           10.0.2.1:8000   10.0.2.254:40462
TIME-WAIT 0      0           10.0.2.1:8000   10.0.2.254:56430
```

Line by line: `LISTEN` is a socket waiting for connections, `ESTAB` is a live conversation, `TIME-WAIT` is a closed connection held for the timeout so late packets are not confused with a new connection. A large number of `TIME-WAIT` sockets on a busy server is normal, not a fault.

## Files and configuration

| Item | Purpose |
|---|---|
| `ss -s` | Socket summary by state |
| `ss -tan state established` | Filter by state |
| `net.ipv4.tcp_fin_timeout` | TIME-WAIT tuning |
| `net.ipv4.tcp_syncookies` | SYN flood mitigation |
| `/proc/net/tcp` | Raw socket table |

## Guided walkthrough

1. Capture a handshake to a local listener.

   ```bash
   python3 -m http.server 8000 & sleep 1
   sudo tcpdump -i lo -nn -c 3 'tcp port 8000' &
   curl -sS -o /dev/null http://127.0.0.1:8000/
   ```

2. Read the flags and the sequence numbers in the output.

3. Check socket states before, during and after.

   ```bash
   ss -tan | head -5
   ```

4. Test UDP behaviour with DNS.

   ```bash
   dig +short +time=2 example.com
   ```

## Common mistakes

### Reading relative sequence numbers as absolute

Cause: tcpdump prints `ack 1` by default.

Fix: add `-S` to see absolute numbers when you need to compare captures.

### Assuming no response means the port is closed

Cause: a silent failure.

Fix: a closed port on a reachable host sends RST; silence usually means a firewall dropped the packet. `nc -zv` and `nmap` distinguish them.

### Confusing TIME-WAIT with a leak

Cause: the sockets accumulate.

Fix: normal for busy servers. Only worry if `ss -s` shows exhaustion of ephemeral ports.

### Believing ping success proves the service

Cause: it is the habit.

Fix: ICMP is layer 3. Test the port.

## Security notes

- Port scanning is a sequence of SYNs; a SYN log is a scan log.
- ICMP is often blocked at the edge, which breaks MTU discovery; blocking it entirely causes mysterious large-transfer failures.
- UDP amplification attacks abuse open services; rate limiting is the control.
- Half-open connections (`SYN-RECV`) in volume indicate a SYN flood; syncookies mitigate it.

## Who uses this

- System administrators: diagnosing slow or refused connections.
- DevOps engineers: load balancers and health checks.
- Network engineers: the foundation of everything else.
- Security practitioners: scans, floods, and capture evidence.
- Support staff: "connection refused" versus "connection timed out".

## Debian and RHEL differences

| Item | Debian family | RHEL family |
|---|---|---|
| `tcpdump` | package | package |
| `ss` | iproute2 | iproute2 |
| SYN cookies default | 1 | 1 |

## Exercises

**Beginner.** Capture a handshake and identify the three packets by their flags.

**Intermediate.** Explain the difference between "connection refused" and a timeout, naming the packet that is missing in each case.

**Challenge.** A web service is slow for some clients only. Write the capture plan and the three specific things you would look for.

## Knowledge check

1. What are the three handshake packets?
2. Why does the server acknowledge seq n+1?
3. What does MSS advertise?
4. Which states are normal on a busy server?
5. What does a missing ICMP reply suggest?

## Summary and further reading

TCP is a numbered conversation, UDP is not, and ICMP is the control channel. Captures prove which packets exist; socket states show what the kernel did with them.

- `man 7 tcp`, `man 7 udp`, `man 7 icmp`, `man 8 ss`
- `man 8 tcpdump`

## Navigation

Previous: [IPv6 addressing](05-ipv6-addressing.md)
Next: [Ports and services](07-ports-and-services.md)
Module: [Module 09 overview](README.md)
