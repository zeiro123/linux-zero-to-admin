---
title: Troubleshooting services
module: 12
lesson: 15
difficulty: intermediate
time: 25 minutes
prerequisites: [12-14]
---

# Troubleshooting services

| | |
|---|---|
| Difficulty | Intermediate |
| Estimated time | 25 minutes |
| Prerequisites | Lesson 12.14 |

## What you will be able to do

- Apply the six-step loop to a failing service under pressure.
- Separate "not running", "not listening", "not permitted" and "not configured".
- Read the log line that names the cause instead of guessing.

## Why it matters

Every lesson in this module ends at the same place: something is not working and you have minutes. The loop is what keeps you from restarting services at random, which destroys the evidence you needed.

## In plain language

Is it running, is it listening, can the client reach the port, does the service accept the request, and what did the log say at the moment it failed.

## Technically

Order: service state, socket state, firewall, configuration validation, logs, then reproduce with a minimal client. Each step eliminates a class of cause, so you never repeat a test.

## Diagram

```mermaid
flowchart TD
    A[service active?] -->|no| L[read error log]
    A -->|yes| B[listening?]
    B -->|no| C[bind address or config]
    B -->|yes| D[reachable?]
    D -->|no| F[firewall or route]
    D -->|yes| G[application response or 5xx]
```

Each branch has one command and one log to read.

## Commands

### The evidence, in one pass

```bash
systemctl is-active nginx; ss -tlnp | grep -E ':8081'
nginx -t
tail -1 /var/log/nginx/error.log
curl -sS -o /dev/null -w 'proxy-status=%{http_code}\n' http://127.0.0.1:8081/
```

```text
2026/12/14 08:54:41 [error] 2424#2424: *7 connect() failed (111: Connection refused) while connecting to upstream
proxy-status=502
```

Line by line: in this captured case the service was active and listening on the proxy port, but the application behind it was not, and the error log named `Connection refused` for the upstream. Five commands took the question from "the site is down" to a specific cause, without a restart.

## Files and configuration

| Evidence | Command |
|---|---|
| Service state | `systemctl status` |
| Listening sockets | `ss -tlnp` |
| Config validity | `nginx -t`, `apache2ctl configtest` |
| Logs | `journalctl -u`, `/var/log/<service>` |
| Firewall | `nft list ruleset`, `firewall-cmd --list-all` |

## Guided walkthrough

1. Reproduce the failure with the smallest client.

   ```bash
   curl -sS -o /dev/null -w '%{http_code}\n' http://127.0.0.1:8081/
   ```

2. Check state and socket before touching anything.

   ```bash
   systemctl is-active nginx; ss -tlnp | grep -E ':8080|:8081'
   ```

3. Read the last error, not the whole log.

   ```bash
   tail -3 /var/log/nginx/error.log
   ```

4. Fix the actual cause and re-run the same test, then record the evidence.

## Common mistakes

### Restarting before reading

Cause: it sometimes helps.

Fix: capture state first; a restart erases the reason.

### Testing from the wrong host

Cause: the tester's network path is fine.

Fix: test from the client side and from the server side; the difference localises the fault.

### Assuming SELinux or the firewall

Cause: those are the usual suspects.

Fix: test with the firewall rule scoped, not disabled; read the audit log for denials.

### Closing the ticket on "it works now"

Cause: the immediate symptom is gone.

Fix: the cause is the deliverable, because it will recur.

## Security notes

- Never disable a firewall or set SELinux permissive to "test" on production.
- Logs contain client addresses and URLs; redact before sharing.
- An unexplained service restart is a possible intrusion indicator, not just a fix.
- Evidence collected during an incident may be needed later; preserve it.

## Who uses this

- System administrators: the daily loop.
- DevOps engineers: incident response.
- Network engineers: separation of network from service faults.
- Security practitioners: distinguishing fault from attack.
- Support staff: escalating with evidence.

## Debian and RHEL differences

| Item | Debian family | RHEL family |
|---|---|---|
| Logs | `/var/log/<service>` | `/var/log/<service>`, `journald` |
| Firewall | `nftables`, `ufw` | `firewalld` |
| MAC | AppArmor | SELinux |

## Exercises

**Beginner.** Take a stopped service through the six steps and record each output.

**Intermediate.** Create a 502 and prove the cause from the log alone.

**Challenge.** Write the incident record for a service outage you have seen: symptom, evidence per step, cause, fix, prevention.

## Knowledge check

1. What are the six steps in order?
2. Why check the socket table after the service state?
3. What does 502 usually mean?
4. Why preserve evidence before restarting?
5. What is the deliverable of an incident?

## Summary and further reading

State, socket, reachability, configuration, logs, reproduce. Each step removes a class of cause, and the log line usually names the rest.

- `man 1 systemctl`, `man 8 ss`, `man 1 journalctl`
- `man 8 nginx`, `man 8 apache2ctl`

## Navigation

Previous: [Directory services with LDAP and FreeIPA](14-ldap-and-freeipa.md)
Next: [Module 13: Security](../13-security/README.md)
Module: [Module 12 overview](README.md)
