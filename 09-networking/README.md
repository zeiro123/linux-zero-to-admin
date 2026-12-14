# Module 09: Networking

From cable to packet to application: address a host, route its traffic, resolve names and prove where a connection fails.

## Objectives

By the end of this module you can:

- Explain layers and place every tool on the right one.
- Address and subnet IPv4 and IPv6 networks, and verify the arithmetic.
- Read routing tables and NAT rules, and build a working port forward.
- Diagnose any connection failure with evidence rather than guesswork.

## Prerequisites

- Module 08

## Time

About 22 hours for lessons and labs at an average pace.

## Lessons

| # | Lesson | Topics |
|---|---|---|
| 01 | [The OSI and TCP/IP models](01-osi-and-tcp-ip-models.md) | layers, encapsulation, which tool proves what |
| 02 | [MAC addresses and Ethernet](02-mac-addresses-and-ethernet.md) | frames, broadcast domains, ARP |
| 03 | [IPv4 addressing](03-ipv4-addressing.md) | private ranges, special addresses, loopback |
| 04 | [CIDR and subnetting with worked examples](04-cidr-and-subnetting-worked-examples.md) | ten worked cases, `ipcalc` |
| 05 | [IPv6 addressing](05-ipv6-addressing.md) | notation, link-local, SLAAC, NDP |
| 06 | [ARP, ICMP, TCP and UDP](06-arp-icmp-tcp-udp.md) | handshake, states, ICMP types |
| 07 | [Ports and services](07-ports-and-services.md) | socket identity, listening, ephemeral |
| 08 | [Routing and NAT](08-routing-and-nat.md) | longest prefix match, SNAT and DNAT |
| 09 | [DNS concepts](09-dns-concepts.md) | hierarchy, records, TTL, failures |
| 10 | [DHCP concepts](10-dhcp-concepts.md) | DORA, leases, reservations |
| 11 | [/etc/hosts, /etc/resolv.conf and nsswitch](11-hosts-resolv-conf-and-nsswitch.md) | resolution order, `getent` |
| 12 | [ip and ss](12-ip-and-ss.md) | object model, filters, persistence |
| 13 | [ping, traceroute, mtr, dig and curl](13-ping-traceroute-mtr-dig-curl.md) | what each proves, curl timing |
| 14 | [tcpdump](14-tcpdump.md) | BPF, reading captures, pcap |
| 15 | [nmcli and NetworkManager](15-nmcli-networkmanager.md) | profiles, static addressing |
| 16 | [netplan and systemd-networkd](16-netplan-systemd-networkd.md) | YAML, renderers, safe apply |
| 17 | [Bonding, VLANs and bridges](17-bonding-vlans-and-bridges.md) | aggregation, tagging, layering |
| 18 | [A network troubleshooting method](18-network-troubleshooting-method.md) | the fixed sequence |

## Labs

| Lab | What it builds |
|---|---|
| [Lab 01: Address and route a host](labs/lab-01-address-and-route-a-host.md) | addressing and route decisions by hand |
| [Lab 02: Subnetting drill](labs/lab-02-subnetting-drill.md) | ten verified subnet calculations |
| [Lab 03: Two-host network](labs/lab-03-two-host-network.md) | namespaces, a router, forwarding, capture |
| [Lab 04: Capture and read](labs/lab-04-capture-and-read.md) | a handshake read from a pcap |
| [Lab 05: Break DNS](labs/lab-05-break-dns.md) | three resolution failures diagnosed |

## Assessment

- [Exercises](exercises.md): fourteen tasks, three tiers
- [Solutions](solutions.md): worked answers, including the quiz
- [Quiz](quiz.md): twenty questions
- [Cheat sheet](cheatsheet.md): one page of commands

## What comes next

[Module 10: Remote access](../10-remote-access/README.md). Feeds projects 03, 09 and 11.

Back to the [repository overview](../README.md) or the [curriculum](../CURRICULUM.md).
