---
title: A forward proxy with Squid
module: 12
lesson: 13
difficulty: intermediate
time: 25 minutes
prerequisites: [12-12]
---

# A forward proxy with Squid

| | |
|---|---|
| Difficulty | Intermediate |
| Estimated time | 25 minutes |
| Prerequisites | Lesson 12.12 |

## What you will be able to do

- Distinguish a forward proxy from a reverse proxy.
- Validate a Squid configuration and read an access log line.
- Apply access control lists and explain the abuse risk of an open proxy.

## Why it matters

A forward proxy is what a client uses to reach the internet; a reverse proxy is what a client uses to reach you. Confusing them leads to either an open relay for web traffic or a service nobody can reach.

## In plain language

The client is configured to send requests to the proxy, which fetches them on its behalf. Every request is logged with a cache result.

## Technically

`squid -k parse` validates configuration without starting. ACLs combine `acl` definitions with `http_access allow|deny` rules, evaluated in order. `TCP_MISS` means not in cache; `TCP_HIT` means served from cache.

## Diagram

```mermaid
flowchart LR
    C[client with proxy setting] --> S[squid]
    S -->|cache miss| I[internet]
    S -->|cache hit| C
```

The client chooses the proxy; that is what makes it forward.

## Commands

### Validate, then prove a request

```bash
squid -k parse 2>&1 | tail -1
curl -sS -o /dev/null -w 'code=%{http_code}\n' -x http://127.0.0.1:3128 http://example.com/
tail -1 /var/log/squid/access.log
```

```text
Processing: refresh_pattern .
code=200
1797239291.264    158 127.0.0.1 TCP_MISS/200 1015 GET http://example.com/ - HIER
```

Line by line: `parse` finished its last directive without error; the proxied request returned 200; the log line records a cache miss with status 200, 1015 bytes, the client address, and the method and URL. That single line answers "did the proxy fetch it, and from where".

### A configuration error, as Squid reports it

```text
2026/12/14 09:04:56| FATAL: http_port: missing Port: 3129]
```

Line by line: a deliberate typo in the port directive stopped Squid with the exact directive named. `-k parse` is how you find this before restarting a working proxy.

## Files and configuration

| Path | Purpose |
|---|---|
| `/etc/squid/squid.conf` | Configuration |
| `/var/log/squid/access.log` | Every request |
| `/var/log/squid/cache.log` | Startup and errors |
| `acl`, `http_access` | Access control |
| `cache_dir` | Cache storage |

## Guided walkthrough

1. Validate configuration before touching the service.

   ```bash
   sudo squid -k parse 2>&1 | tail -2
   ```

2. Add a restrictive ACL set.

   ```text
   acl lab_net src 10.0.1.0/24
   http_access allow lab_net
   http_access deny all
   ```

3. Start it and prove a request works and is logged.

   ```bash
   curl -sS -o /dev/null -w '%{http_code}\n' -x http://127.0.0.1:3128 http://example.com/
   tail -1 /var/log/squid/access.log
   ```

4. Prove a denied client is refused.

   ```bash
   curl -sS -o /dev/null -w '%{http_code}\n' -x http://127.0.0.1:3128 http://example.com/ 2>&1 | tail -1
   ```

## Common mistakes

### Open proxy on the internet

Cause: `http_access allow all` left in place while the port is exposed.

Fix: ACL to your networks, deny all else, and firewall the port.

### Config parses but the service will not start

Cause: cache directories not initialised.

Fix: `squid -z`, and check permissions on the cache and log directories.

### Cache not used

Cause: object too large, or `refresh_pattern` too aggressive.

Fix: read the log result codes; `TCP_MISS` with a small object usually means caching is disabled for it.

### Expecting a forward proxy to protect the servers

Cause: proxies feel like security.

Fix: it is client-side egress control; the reverse proxy is what protects servers.

## Security notes

- An open forward proxy is abused for spam, scanning and anonymised attacks within hours.
- Proxy logs are a record of every URL a user visited; treat them as personal data.
- Interception proxies break TLS pinning and are not equivalent to a firewall.
- Authenticate users where the client population is not trusted by network position.

## Who uses this

- System administrators: egress control and caching.
- DevOps engineers: build proxies with allowed registries.
- Network engineers: internet access for isolated segments.
- Security practitioners: egress visibility.
- Support staff: "the proxy blocks this site".

## Debian and RHEL differences

| Item | Debian family | RHEL family |
|---|---|---|
| Package | `squid` | `squid` |
| Service | `squid` | `squid` |
| SELinux port label | n/a | may need `semanage port` |

## Exercises

**Beginner.** Validate the configuration and fetch one URL through the proxy.

**Intermediate.** Restrict the proxy to one subnet and prove another is refused.

**Challenge.** Design egress control for a build fleet: which destinations, how you would allow list updates, and what you would log.

## Knowledge check

1. What distinguishes a forward proxy from a reverse proxy?
2. What does `squid -k parse` do?
3. What does `TCP_MISS` mean?
4. Why is an open proxy dangerous?
5. What initialises cache directories?

## Summary and further reading

A forward proxy is chosen by the client and must be restricted. Validate with `-k parse`, read `access.log` for the truth, and never expose it open.

- `man 8 squid`, `man 5 squid.conf`
- Squid documentation: <http://www.squid-cache.org/Doc/config/>

## Navigation

Previous: [Time synchronisation with chrony](12-ntp-and-chrony.md)
Next: [Directory services with LDAP and FreeIPA](14-ldap-and-freeipa.md)
Module: [Module 12 overview](README.md)
