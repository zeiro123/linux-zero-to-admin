---
title: tcpdump
module: 09
lesson: 14
difficulty: intermediate
time: 35 minutes
prerequisites: [09-13]
---

# tcpdump

| | |
|---|---|
| Difficulty | Intermediate |
| Estimated time | 35 minutes |
| Prerequisites | Lesson 09.13 |

## What you will be able to do

- Write BPF filters that select the packets you need.
- Read a capture without Wireshark.
- Save and reload a pcap file.
- Capture without capturing other people's data.

## Why it matters

A capture is the only evidence that shows what actually crossed the wire. Every other tool reports what some layer believed; tcpdump reports what happened.

## In plain language

tcpdump puts an interface into promiscuous mode, filters packets with a small expression language, and prints or saves them.

The filter is applied in the kernel, so a tight filter is both faster and safer than filtering afterwards.

## Technically

BPF expressions combine primitives: `host`, `net`, `port`, `portrange`, `proto`, `tcp`, `udp`, `icmp`, `arp`, plus direction (`src`, `dst`) and logical operators (`and`, `or`, `not`).

Common flags: `-i` interface, `-n` no name resolution, `-nn` no port names either, `-c` count, `-s` snaplen, `-w` write pcap, `-r` read pcap, `-A` ASCII payload, `-e` link headers.

On a switched network you see only your own traffic unless the switch is configured to mirror.

## Diagram

```mermaid
flowchart LR
    N[NIC] --> F[BPF filter in kernel]
    F --> P[print or pcap]
    P --> W[Wireshark or tshark]
```

The filter runs before anything reaches user space.

## Commands

### A handshake, captured and read

```bash
tcpdump -i r1 -nn -c 3 'tcp port 8080'
```

```text
07:09:12.753902 IP 10.0.1.1.56436 > 10.0.1.254.8080: Flags [S], seq 440473267, win 64240, options [mss 1460,sackOK,TS
07:09:12.753943 IP 10.0.1.254.8080 > 10.0.1.1.56436: Flags [S.], seq 3947401194, ack 440473268, win 65160, options [mss
07:09:12.753953 IP 10.0.1.1.56436 > 10.0.1.254.8080: Flags [.], ack 1, win 63, options [nop,nop,TS val 1481687491 ecr
```

Line by line: `-nn` keeps ports numeric, `-c 3` stops after three packets, and the filter selected only that port. The three flags `[S]`, `[S.]`, `[.]` are the handshake; the MSS option in the first two is where fragmentation problems announce themselves.

### Saving for later

```bash
tcpdump -i eth0 -nn -s 0 -w /tmp/cap.pcap 'not port 22'
tcpdump -r /tmp/cap.pcap -nn | head -5
```

Line by line: `-s 0` captures full packets rather than truncating, `-w` writes instead of printing, and `not port 22` keeps your own session out of the capture, which matters when capturing over SSH.

## Files and configuration

| Flag | Purpose |
|---|---|
| `-i any` | All interfaces, Linux only |
| `-s 0` | Full packet |
| `-w file` | Write pcap |
| `-A` | ASCII payload |
| `-e` | Link-layer headers |
| `-c N` | Stop after N |

## Guided walkthrough

1. Capture a DNS query and read it.

   ```bash
   sudo timeout 10 tcpdump -i any -nn -c 4 'udp port 53' & sleep 1; dig +short example.com >/dev/null
   ```

2. Capture HTTP request and response payloads.

   ```bash
   sudo timeout 10 tcpdump -i lo -nn -A -c 6 'tcp port 8000'
   ```

3. Save and reload.

   ```bash
   sudo tcpdump -i any -nn -c 20 -w /tmp/c.pcap 'icmp or arp'; sudo tcpdump -r /tmp/c.pcap -nn | head -6
   ```

4. Count retransmissions in a capture.

   ```bash
   sudo tcpdump -r /tmp/c.pcap -nn 'tcp[tcpflags] & tcp-syn != 0' 2>/dev/null | wc -l
   ```

## Common mistakes

### Capturing over SSH without excluding your own port

Cause: the filter was about the target.

Fix: always add `not port 22` (or your port) when the session runs over the interface.

### Truncated packets and missing payload

Cause: default snaplen.

Fix: `-s 0`.

### Name resolution slowing the capture

Cause: reverse lookups per packet.

Fix: `-n` or `-nn`.

### Expecting to see other hosts on a switch

Cause: promiscuous mode was on.

Fix: use port mirroring or capture on the path.

## Security notes

- Captures contain credentials, personal data and payloads; treat pcap files as sensitive and delete them.
- Capturing traffic you are not authorised to capture may be unlawful; get permission in writing.
- A capture in a shared directory is a data leak; write to a restricted location.
- Packet capture requires `CAP_NET_RAW`; granting it broadly is a risk.

## Who uses this

- System administrators: protocol-level diagnosis.
- DevOps engineers: service debugging and retransmission analysis.
- Network engineers: the everyday tool.
- Security practitioners: evidence and exfiltration analysis.
- Support staff: escalation with evidence attached.

## Debian and RHEL differences

| Item | Debian family | RHEL family |
|---|---|---|
| Package | `tcpdump` | `tcpdump` |
| `wireshark`/`tshark` | package | package |
| Capability | `CAP_NET_RAW` | `CAP_NET_RAW` |

## Exercises

**Beginner.** Write a filter that captures only ARP traffic on one interface.

**Intermediate.** Capture a TCP handshake to a local port, save it, reload it, and identify the three packets.

**Challenge.** A service shows slow responses for 5 percent of connections. Write the capture plan, the filters, and the three signatures you would look for.

## Knowledge check

1. Where is the BPF filter evaluated?
2. Why exclude your own SSH port?
3. What does `-s 0` do?
4. What does `-nn` change?
5. Why are pcap files sensitive?

## Summary and further reading

tcpdump shows what crossed the wire, filtered in the kernel. Write tight filters, exclude your own session, save full packets, and protect the files.

- `man 8 tcpdump`, `man 7 pcap-filter`
- `man 1 tshark`

## Navigation

Previous: [ping, traceroute, mtr, dig and curl](13-ping-traceroute-mtr-dig-curl.md)
Next: [nmcli and NetworkManager](15-nmcli-networkmanager.md)
Module: [Module 09 overview](README.md)
