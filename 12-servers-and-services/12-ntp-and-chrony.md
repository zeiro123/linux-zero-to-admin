---
title: Time synchronisation with chrony
module: 12
lesson: 12
difficulty: intermediate
time: 25 minutes
prerequisites: [12-11]
---

# Time synchronisation with chrony

| | |
|---|---|
| Difficulty | Intermediate |
| Estimated time | 25 minutes |
| Prerequisites | Lesson 12.11 |

## What you will be able to do

- Read `chronyc sources` and say whether the clock is disciplined.
- Explain stepping versus slewing and why it matters.
- Serve time to an isolated network.

## Why it matters

Time is a correctness dependency: TLS validation, Kerberos, log correlation, databases and distributed systems all fail in confusing ways when clocks drift. It is also one of the cheapest things to get right.

## In plain language

chrony asks several time servers, picks the best, and gradually adjusts your clock. A large offset at boot can be stepped; small offsets are slewed so time never goes backwards.

## Technically

`chronyd -Q` performs a one-off measurement without disciplining the clock, which is how you test reachability safely. `makestep` allows a step under defined conditions. Serving time requires `allow` in `chrony.conf`.

## Diagram

```mermaid
flowchart LR
    P[pool.ntp.org] --> C[chronyd]
    C -->|slew small offsets| K[system clock]
    C -->|step if allowed| K
    L[local clients] --> C
```

One host can serve many, once it is disciplined itself.

## Commands

### A measurement you can trust

```bash
chronyd -Q 'pool pool.ntp.org iburst'
```

```text
2026-12-14T09:04:52Z Disabled control of system clock
2026-12-14T09:04:56Z System clock wrong by -0.045084 seconds (ignored)
2026-12-14T09:04:56Z chronyd exiting
```

Line by line: `-Q` deliberately does not touch the clock, so it is safe on a production host. It measured the local clock 45 milliseconds behind the reference. That is a healthy offset for a host syncing regularly, and a warning sign for one that is not.

## Files and configuration

| Path | Purpose |
|---|---|
| `/etc/chrony/chrony.conf` | Sources and behaviour |
| `chronyc sources -v` | Source state |
| `chronyc tracking` | Current offset and drift |
| `makestep 1.0 3` | Allow a step in the first three updates |

## Guided walkthrough

1. Measure without changing anything.

   ```bash
   sudo chronyd -Q 'pool pool.ntp.org iburst' 2>&1 | tail -2
   ```

2. Read the source table once a daemon runs.

   ```bash
   chronyc sources -v 2>/dev/null | head -6
   ```

3. Check the tracking figures.

   ```bash
   chronyc tracking 2>/dev/null | grep -E 'System time|Last offset|Stratum'
   ```

4. Serve time on an isolated network.

   ```text
   allow 10.0.1.0/24
   local stratum 10
   ```

## Common mistakes

### NTP blocked at the firewall

Cause: UDP 123 is outbound only in the rules.

Fix: allow outbound 123 to your chosen servers, and do not expose a server to the internet unnecessarily.

### Stepping a production clock at the wrong time

Cause: `makestep` set too broadly.

Fix: allow a step only at startup, then slew; a backwards step breaks timers and logs.

### Serving time from an unsynchronised host

Cause: `allow` was added.

Fix: a server should be disciplined first; otherwise it spreads its own error.

### Containers with their own clocks

Cause: assumption that the host's clock is shared.

Fix: containers share the kernel clock; only VMs have independent clocks that need syncing.

## Security notes

- Unauthenticated NTP can be spoofed; NTS or a trusted internal source reduces that.
- A large time jump can invalidate Kerberos tickets and TLS validity checks.
- Serving time publicly invites amplification abuse; restrict `allow`.
- Log timestamps are evidence only if the clocks are trustworthy.

## Who uses this

- System administrators: every server.
- DevOps engineers: build and log correlation.
- Network engineers: time hierarchy on devices.
- Security practitioners: evidence integrity.
- Support staff: "certificates suddenly invalid" after a clock jump.

## Debian and RHEL differences

| Item | Debian family | RHEL family |
|---|---|---|
| Package | `chrony` | `chrony` |
| Config | `/etc/chrony/chrony.conf` | `/etc/chrony.conf` |
| Service | `chrony` | `chronyd` |

## Exercises

**Beginner.** Measure the offset with `chronyd -Q` and explain why it does not change the clock.

**Intermediate.** Read `chronyc tracking` and say whether the host is disciplined.

**Challenge.** Design time for an isolated network with no internet access, naming the stratum and the sources.

## Knowledge check

1. What does `-Q` do?
2. What is the difference between stepping and slewing?
3. Which command shows current offset and drift?
4. Why must a time server be disciplined first?
5. What breaks when a clock jumps backwards?

## Summary and further reading

Time is a dependency, not a detail. Measure with `-Q`, read `sources` and `tracking`, and serve only once disciplined.

- `man 8 chronyd`, `man 1 chronyc`
- `man 5 chrony.conf`

## Navigation

Previous: [Mail concepts](11-mail-concepts.md)
Next: [A forward proxy with Squid](13-forward-proxy.md)
Module: [Module 12 overview](README.md)
