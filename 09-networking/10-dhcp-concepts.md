---
title: DHCP concepts
module: 09
lesson: 10
difficulty: beginner
time: 20 minutes
prerequisites: [09-09]
---

# DHCP concepts

| | |
|---|---|
| Difficulty | Beginner |
| Estimated time | 20 minutes |
| Prerequisites | Lesson 09.09 |

## What you will be able to do

- Describe the four-step exchange and what each message carries.
- Explain leases, renewals and what happens when the server is gone.
- Distinguish reservations from static addressing.
- Diagnose a host that got an address from the wrong server.

## Why it matters

DHCP is how most hosts get an address, a gateway, a resolver and a domain. When it fails, everything downstream fails, and the symptom (`169.254.x.x`) points at a cause nobody configured.

## In plain language

The client asks, a server offers, the client requests that offer, the server acknowledges. The address comes with a lease, and the client renews it before it expires.

## Technically

DORA: Discover (broadcast), Offer, Request, Acknowledge. The lease has a duration; at 50 percent the client renews with the server, at 87.5 percent it tries any server.

Options carry everything else: 3 default gateway, 6 DNS servers, 15 domain name, 51 lease time, 53 message type. Relay agents forward requests across subnets because broadcasts do not cross routers.

A reservation binds a fixed address to a MAC address; the host still uses DHCP, so changing the gateway means changing the server, not every host.

## Diagram

```mermaid
sequenceDiagram
    participant C as Client
    participant S as DHCP server
    C->>S: DISCOVER (broadcast)
    S->>C: OFFER 10.0.1.50
    C->>S: REQUEST 10.0.1.50
    S->>C: ACK lease 24h
```

Four messages, then the host configures itself.

## Commands

### Current lease

```bash
ip -brief addr show dev eth0
```

```text
eth0@if658       UP             172.17.0.2/16
```

Line by line: an address is present, but `ip` does not say whether DHCP or a static assignment produced it. The lease details live with the client: `networkctl status`, `nmcli` or the distribution's DHCP client files.

### Asking for a new one

```bash
sudo dhclient -v eth0 2>&1 | head -8
```

Line by line: `-v` shows the four steps as they happen. In a container this usually reports an existing lease rather than performing DORA, which is why the DHCP labs use VMs.

## Files and configuration

| Path | Purpose |
|---|---|
| `/var/lib/dhcp/dhclient.leases` | Debian lease file |
| `/var/lib/NetworkManager/` | NetworkManager leases |
| `/etc/dhcp/dhcpd.conf` | Server configuration, `isc-dhcp-server` |
| Option 3 / 6 / 15 / 51 | Gateway / DNS / domain / lease |
| Relay (`dhcrelay`) | Forward across subnets |

## Guided walkthrough

1. Determine what configured your address.

   ```bash
   ip -brief addr; command -v dhclient nmcli networkctl
   ```

2. Find the lease file, if any.

   ```bash
   ls -l /var/lib/dhcp/ /var/lib/NetworkManager/ 2>/dev/null | head -5
   ```

3. In a VM, watch DORA.

   ```bash
   sudo timeout 20 dhclient -v -r eth0; sudo timeout 20 dhclient -v eth0
   ```

4. Explain a `169.254.x.x` address: no server answered, so the client self-assigned.

## Common mistakes

### Static address inside the DHCP pool

Cause: it seemed convenient.

Fix: exclude static addresses from the pool, or the server will hand them out.

### Two DHCP servers on one segment

Cause: a router and a server both offering.

Fix: the client takes the first offer. Restrict with relay configuration or switch features.

### Expecting a reservation to be a static configuration

Cause: the address never changes.

Fix: the host still depends on DHCP; if the server is down at boot, the host has no lease.

### Long leases and slow remediation

Cause: 30-day leases look efficient.

Fix: shorter leases for changing networks, with reservations for stability.

## Security notes

- DHCP is unauthenticated; a rogue server can hand out a hostile gateway or resolver.
- Switch features (DHCP snooping) are the real control, not the client.
- Lease databases reveal device fingerprints and hostnames; treat them as inventory data.
- A hostile DNS option can redirect an entire subnet.

## Who uses this

- System administrators: address management.
- DevOps engineers: cloud metadata and bootstrapping.
- Network engineers: pools, relays and reservations.
- Security practitioners: rogue server detection.
- Support staff: "no internet" after a `169.254` address.

## Debian and RHEL differences

| Item | Debian family | RHEL family |
|---|---|---|
| Client | `isc-dhcp-client` | `dhcp-client` |
| Server package | `isc-dhcp-server` | `dhcp-server` |
| Lease path | `/var/lib/dhcp/` | `/var/lib/dhclient/` |

## Exercises

**Beginner.** Name the four DHCP messages and what each carries.

**Intermediate.** Explain what a host does at 50 percent and 87.5 percent of its lease.

**Challenge.** Design addressing for a guest network where unknown devices must get addresses but servers must keep the same ones, without touching the servers' configuration.

## Knowledge check

1. What does DORA stand for?
2. What carries the default gateway?
3. When does a client renew?
4. What does a relay agent do?
5. What does a `169.254.x.x` address mean?

## Summary and further reading

DHCP is four messages and a lease, plus options that configure everything else. Reservations keep addresses stable while leaving the host dependent on the server.

- `man 5 dhcp-options`, `man 8 dhclient`
- `man 5 dhcpd.conf`

## Navigation

Previous: [DNS concepts](09-dns-concepts.md)
Next: [/etc/hosts, /etc/resolv.conf and nsswitch](11-hosts-resolv-conf-and-nsswitch.md)
Module: [Module 09 overview](README.md)
