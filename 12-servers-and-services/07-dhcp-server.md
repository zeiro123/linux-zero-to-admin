---
title: A DHCP server
module: 12
lesson: 07
difficulty: intermediate
time: 25 minutes
prerequisites: [12-06]
---

# A DHCP server

| | |
|---|---|
| Difficulty | Intermediate |
| Estimated time | 25 minutes |
| Prerequisites | Lesson 12.06 |

## What you will be able to do

- Declare a subnet, a range and options, and validate the file.
- Add a reservation without changing the client.
- Read the lease database to answer "who has which address".

## Why it matters

An address pool that is wrong or exhausted takes a segment down, and the symptom on the client is a link-local address that says nothing about the cause. The server's own configuration test catches most of it before you restart.

## In plain language

You describe a subnet, a range inside it, and the options clients should receive. Reservations pin an address to a MAC.

## Technically

`dhcpd -t -cf file` tests the configuration without touching the running server. `authoritative` makes the server send NAKs for wrong addresses; without it, clients can keep stale leases. The lease database is a text file of current assignments.

## Diagram

```mermaid
flowchart LR
    C[client DISCOVER] --> S[dhcpd]
    S --> R{range or reservation?}
    R -->|range| L[offer from pool]
    R -->|reservation| F[offer fixed address]
```

Reservations live outside the pool so the pool cannot hand them out.

## Commands

### Validate before restarting

```bash
dhcpd -t -cf /etc/dhcp/dhcpd.conf
```

```text
Database file: /var/lib/dhcp/dhcpd.leases
PID file: /var/run/dhcpd.pid
```

Line by line: exit 0 with those two paths means the file parsed and the server knows where its state lives. A syntax error prints the line number and no paths, which is why this test is cheap insurance.

## Files and configuration

| Path | Purpose |
|---|---|
| `/etc/dhcp/dhcpd.conf` | Configuration |
| `/var/lib/dhcp/dhcpd.leases` | Current leases |
| `/etc/default/isc-dhcp-server` | Interface binding, Debian |
| `dhcpd -t` | Configuration test |

## Guided walkthrough

1. Write a subnet with a range and a reservation.

   ```bash
   sudo tee /etc/dhcp/dhcpd.conf >/dev/null <<'EOF'
   option domain-name "lab.local";
   option domain-name-servers 10.0.1.53;
   default-lease-time 600;
   max-lease-time 7200;
   authoritative;
   subnet 10.0.1.0 netmask 255.255.255.0 {
     range 10.0.1.100 10.0.1.150;
     option routers 10.0.1.1;
   }
   host printer {
     hardware ethernet 02:00:00:00:00:01;
     fixed-address 10.0.1.30;
   }
   EOF
   ```

2. Test it.

   ```bash
   sudo dhcpd -t -cf /etc/dhcp/dhcpd.conf && echo valid
   ```

3. Restart and watch a client.

   ```bash
   sudo systemctl restart isc-dhcp-server; sudo tail -5 /var/lib/dhcp/dhcpd.leases
   ```

4. Find who holds an address.

   ```bash
   sudo grep -B2 '10.0.1.10' /var/lib/dhcp/dhcpd.leases | head -6
   ```

## Common mistakes

### Static addresses inside the pool

Cause: the range was set first and hosts configured by hand later.

Fix: exclude statics from the range, or the server will eventually assign one to something else.

### Server starts on the wrong interface

Cause: default binds to the first interface.

Fix: set `INTERFACESv4` explicitly.

### Clients keep old addresses

Cause: not authoritative, so no NAK.

Fix: `authoritative;` once the server is the only one on the segment.

### Relay missing on a routed segment

Cause: DHCP broadcasts do not cross routers.

Fix: configure a relay (`dhcrelay`) or the router's DHCP helper.

## Security notes

- DHCP is unauthenticated; a rogue server can hand out a hostile gateway or DNS.
- Switch DHCP snooping is the real control; the server cannot enforce it.
- Lease data reveals hostnames and MAC addresses: inventory-grade personal data.
- Keep the service on the segments it serves; do not expose it beyond them.

## Who uses this

- System administrators: address management.
- DevOps engineers: lab and overlay networks.
- Network engineers: pools, reservations, relays.
- Security practitioners: rogue server detection.
- Support staff: "no address" incidents.

## Debian and RHEL differences

| Item | Debian family | RHEL family |
|---|---|---|
| Package | `isc-dhcp-server` | `dhcp-server` |
| Interface config | `/etc/default/isc-dhcp-server` | `/etc/sysconfig/dhcpd` |
| Service | `isc-dhcp-server` | `dhcpd` |

## Exercises

**Beginner.** Write a subnet declaration and validate it.

**Intermediate.** Add a reservation and explain why it must be outside the range.

**Challenge.** A segment has two DHCP servers by accident. Describe the client behaviour and the two ways to resolve it.

## Knowledge check

1. What does `dhcpd -t` do?
2. What does `authoritative` change?
3. Why must reservations sit outside the pool?
4. What file records current leases?
5. What is needed on a routed segment?

## Summary and further reading

DHCP is a subnet, a range and options, validated before restart. Keep statics out of the pool and read the lease file for the truth.

- `man 5 dhcpd.conf`, `man 8 dhcpd`
- `man 8 dhcrelay`

## Navigation

Previous: [A DNS server with BIND](06-dns-server-bind.md)
Next: [A file server](08-file-server.md)
Module: [Module 12 overview](README.md)
