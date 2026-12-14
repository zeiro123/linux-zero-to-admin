---
title: A DNS server with BIND
module: 12
lesson: 06
difficulty: advanced
time: 35 minutes
prerequisites: [12-05]
---

# A DNS server with BIND

| | |
|---|---|
| Difficulty | Advanced |
| Estimated time | 35 minutes |
| Prerequisites | Lesson 12.05 |

## What you will be able to do

- Write a zone file and validate it before loading.
- Explain SOA fields and why the serial matters.
- Test authoritative answers and refuse transfers.

## Why it matters

Running authoritative DNS is one of the few services where a typo can take a whole domain off the internet, and where the tooling gives you a validator if you choose to use it.

## In plain language

A zone file is the source of truth for one domain. The SOA record carries the serial and timers; NS records name the servers; A records map names to addresses.

## Technically

`named-checkzone` validates a zone file; `named-checkconf` validates the configuration. The serial increments on every change — secondaries use it to decide whether to transfer. `allow-transfer { none; }` stops zone copying by anyone who asks.

## Diagram

```mermaid
flowchart LR
    Z["db.lab.local"] --> C{named-checkzone}
    C -->|ok| L[named loads it]
    L --> Q[dig answers authoritative]
    L -->|allow-transfer none| X[AXFR refused]
```

Validate, load, then prove both the answer and the refusal.

## Commands

### Load, answer, refuse

```bash
named-checkzone lab.local /etc/bind/db.lab.local
dig @127.0.0.1 www.lab.local A +short
dig @127.0.0.1 lab.local AXFR
```

```text
zone lab.local/IN: loaded serial 2026121401
OK
10.0.1.10
; Transfer failed.
```

Line by line: the validator loads the zone and reports the serial it read. `dig` returns the address, proving the server answers authoritatively. `AXFR` fails, which is the intended result of `allow-transfer { none; }` — a refusal you should test, not assume.

## Files and configuration

| Path | Purpose |
|---|---|
| `/etc/bind/named.conf` | Main configuration |
| `/etc/bind/named.conf.local` | Local zones |
| `/etc/bind/db.<zone>` | Zone data |
| `/var/cache/bind/` | Working directory |
| `rndc reload` | Reload without restart |

## Guided walkthrough

1. Write the zone with an SOA, NS, A and MX.

   ```bash
   sudo tee /etc/bind/db.lab.local >/dev/null <<'EOF'
   $TTL 300
   @   IN  SOA ns1.lab.local. hostmaster.lab.local. (2026121401 3600 900 604800 300)
   @   IN  NS  ns1.lab.local.
   ns1 IN  A   127.0.0.1
   www IN  A   10.0.1.10
   @   IN  MX  10 mail.lab.local.
   EOF
   ```

2. Validate both files.

   ```bash
   named-checkzone lab.local /etc/bind/db.lab.local
   named-checkconf && echo "config ok"
   ```

3. Load and query.

   ```bash
   sudo rndc reload 2>/dev/null || sudo systemctl reload named
   dig @127.0.0.1 www.lab.local +short
   ```

4. Prove transfer is refused.

   ```bash
   dig @127.0.0.1 lab.local AXFR | grep -E 'Transfer failed|XFR size'
   ```

## Common mistakes

### Zone loads but nothing resolves

Cause: the zone is defined but not referenced, or the server is not listening on that address.

Fix: check `named-checkconf`, then `dig @<address>`; test the server you think you are asking.

### Serial not incremented

Cause: the file was edited and reloaded.

Fix: secondaries ignore the change. Increment the serial, every time.

### Missing trailing dots

Cause: `www.lab.local` looks complete.

Fix: in zone files, a name without a trailing dot is relative to the origin and gets the zone appended twice.

### Transfers allowed to the world

Cause: `allow-transfer` left at default.

Fix: `allow-transfer { none; }` unless a secondary needs it, then list it.

## Security notes

- A publicly reachable authoritative server should not be a recursive resolver for the world; separate roles.
- `allow-query` limits who may ask; `allow-recursion` limits who may use it as a resolver.
- Zone data is public by nature, but AXFR hands over the whole map in one request.
- DNSSEC signs the data; it protects against forgery, not against a wrong record.

## Who uses this

- System administrators: internal zones.
- DevOps engineers: service discovery for private networks.
- Network engineers: authoritative external DNS.
- Security practitioners: recursion abuse and zone exposure.
- Support staff: "the name does not resolve" triage.

## Debian and RHEL differences

| Item | Debian family | RHEL family |
|---|---|---|
| Config dir | `/etc/bind` | `/etc/named` |
| Service | `named` | `named` |
| Working dir | `/var/cache/bind` | `/var/named` |

## Exercises

**Beginner.** Write a zone with one A record and prove it answers.

**Intermediate.** Add an MX record and query it with `dig`.

**Challenge.** Explain what happens to a secondary when the serial is not incremented, and how you would detect the drift.

## Knowledge check

1. Which tool validates a zone file?
2. What does the serial control?
3. What does a missing trailing dot do to a name?
4. What stops AXFR?
5. Why separate authoritative and recursive roles?

## Summary and further reading

BIND is zone data plus validation plus access control. Validate, increment the serial, test answers and refusals.

- `man 8 named`, `man 5 named.conf`, `man 1 dig`
- `man 8 named-checkzone`

## Navigation

Previous: [Reverse proxy and load balancing](05-reverse-proxy-and-load-balancing.md)
Next: [A DHCP server](07-dhcp-server.md)
Module: [Module 12 overview](README.md)
