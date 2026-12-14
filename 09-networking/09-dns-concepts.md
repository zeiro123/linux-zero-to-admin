---
title: DNS concepts
module: 09
lesson: 09
difficulty: intermediate
time: 30 minutes
prerequisites: [09-08]
---

# DNS concepts

| | |
|---|---|
| Difficulty | Intermediate |
| Estimated time | 30 minutes |
| Prerequisites | Lesson 09.08 |

## What you will be able to do

- Describe the resolution chain from stub resolver to authoritative server.
- Read the record types that matter operationally.
- Explain TTL and caching, and why a change is not instant.
- Recognise the three common failure modes.

## Why it matters

Most "the service is down" incidents are name resolution. A wrong record, an expired domain, a resolver that cannot reach upstream, or a TTL still counting down: all produce the same user complaint.

## In plain language

Your host asks a resolver. The resolver walks the hierarchy from the root, through the top-level domain, to the authoritative server, and caches the answer for the TTL.

## Technically

| Record | Purpose |
|---|---|
| A / AAAA | IPv4 / IPv6 address |
| CNAME | Alias to another name |
| MX | Mail exchanger |
| TXT | Arbitrary text, SPF and verification |
| NS | Delegation to authoritative servers |
| SOA | Zone parameters, including default TTL |
| PTR | Reverse lookup |

Resolution is recursive from the client's perspective: the resolver does the walking. Caching respects TTL; a low TTL means faster changes and more queries.

## Diagram

```mermaid
flowchart LR
    C[stub resolver] --> R[recursive resolver]
    R --> Root[Root]
    R --> TLD[.com]
    R --> Auth[authoritative]
    Auth --> R
    R -->|cached for TTL| C
```

One question from the client, several from the resolver.

## Commands

### A real query

```bash
dig example.com
```

```text
;; ->>HEADER<<- opcode: QUERY, status: NOERROR, id: 25470
;; Query time: 0 msec
;; SERVER: 192.168.65.7#53(192.168.65.7) (UDP)
```

Line by line: `status: NOERROR` is the answer code to check first; `SERVER` names the resolver that answered, which is not necessarily the authoritative one. `Query time: 0 msec` means it came from cache.

### The answer records

```bash
dig +noall +answer example.com A
```

```text
example.com.		299	IN	A	172.66.147.243
example.com.		299	IN	A	104.20.23.154
```

Line by line: two A records, both valid, with 299 seconds of TTL left. A client may use either, which is how load spreading works and why "it works for me" happens.

## Files and configuration

| Path | Purpose |
|---|---|
| `/etc/resolv.conf` | Resolver list and search domains |
| `/etc/nsswitch.conf` | Resolution order |
| `/etc/hosts` | Static overrides |
| `dig +trace` | Walk from the root |
| `systemd-resolved` | Local caching stub |

## Guided walkthrough

1. Query through your resolver.

   ```bash
   dig +short example.com
   ```

2. Ask the authoritative servers instead.

   ```bash
   dig +trace example.com A 2>/dev/null | tail -8
   ```

3. Read the TTL twice to see caching.

   ```bash
   dig +noall +answer example.com A | head -2; sleep 2; dig +noall +answer example.com A | head -2
   ```

4. Check the status code for a name that does not exist.

   ```bash
   dig +noall +comments nonexistent.example.com 2>/dev/null | head -4
   ```

## Common mistakes

### Expecting a DNS change immediately

Cause: the record was updated at the authority.

Fix: wait for the old TTL to expire at every cache in the path.

### Blaming the application for a name that resolves to the wrong address

Cause: the connection fails, so the app looks guilty.

Fix: `dig` the name and compare with what the application is configured to use.

### A low TTL as a permanent setting

Cause: it makes changes faster.

Fix: permanent 30-second TTLs multiply query load; lower it before a planned change, raise it after.

### `NXDOMAIN` from a search domain mismatch

Cause: `/etc/resolv.conf` appends a search suffix.

Fix: use a fully qualified name with a trailing dot when testing.

## Security notes

- DNS is unauthenticated by default; DNSSEC adds signatures, and DoT/DoH add encryption.
- An attacker who controls a resolver controls what names mean; use resolvers you trust.
- DNS tunnelling and exfiltration are common, which is why DNS logging matters.
- Subdomain takeover happens when a CNAME points at a deprovisioned service.

## Who uses this

- System administrators: resolver configuration.
- DevOps engineers: service discovery and TTLs during cutovers.
- Network engineers: zone delegation and recursion.
- Security practitioners: DNS as an attack and evidence channel.
- Support staff: the first check for "site not found".

## Debian and RHEL differences

| Item | Debian family | RHEL family |
|---|---|---|
| `dig` | `bind9-dnsutils` | `bind-utils` |
| Stub resolver | `systemd-resolved` common | `systemd-resolved` |
| Local cache | `systemd-resolved` | `systemd-resolved` |

## Exercises

**Beginner.** Show the A records for a name and their TTLs.

**Intermediate.** Use `+trace` to name the authoritative servers for a domain.

**Challenge.** A cutover must take effect within five minutes. Write the sequence of TTL changes relative to the cutover and explain the risk of each step.

## Knowledge check

1. What does a resolver do that a stub client does not?
2. What does TTL control?
3. Which record type maps a name to IPv4?
4. What does `NOERROR` mean?
5. Why can two clients get different answers?

## Summary and further reading

DNS is a cached hierarchy: resolvers walk it, TTLs bound how long answers live, and record types encode meaning. Check the status code first, then the records, then the resolver.

- `man 1 dig`, `man 5 resolv.conf`
- `man 8 resolved`

## Navigation

Previous: [Routing and NAT](08-routing-and-nat.md)
Next: [DHCP concepts](10-dhcp-concepts.md)
Module: [Module 09 overview](README.md)
