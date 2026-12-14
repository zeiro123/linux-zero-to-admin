---
title: ping, traceroute, mtr, dig and curl
module: 09
lesson: 13
difficulty: beginner
time: 30 minutes
prerequisites: [09-12]
---

# ping, traceroute, mtr, dig and curl

| | |
|---|---|
| Difficulty | Beginner |
| Estimated time | 30 minutes |
| Prerequisites | Lesson 09.12 |

## What you will be able to do

- State exactly what each tool proves, and what it does not.
- Read traceroute output where hops show `*`.
- Use curl's timing breakdown to split DNS, connect, TLS and transfer.
- Choose the next tool from the evidence rather than by habit.

## Why it matters

`ping` succeeding and the site being down is not a contradiction; it is two different layers. Knowing which tool answers which question is what turns a pile of tests into a diagnosis.

## In plain language

`ping` asks "is the host reachable at layer 3". `traceroute` asks "which routers are on the path". `mtr` does both continuously. `dig` asks "what does the name resolve to". `curl` asks "what does the application actually return, and how long did each phase take".

## Technically

ICMP echo tests reachability and round-trip time but is often filtered. Traceroute relies on TTL expiry and ICMP time-exceeded messages, so a hop that drops ICMP appears as `*` even though traffic passes.

`curl -w` exposes `time_namelookup`, `time_connect`, `time_appconnect`, `time_starttransfer` and `time_total`, which is the fastest way to attribute latency.

## Diagram

```mermaid
flowchart LR
    P[ping] --> L3[layer 3 reachability]
    T[traceroute] --> PATH[path and loss per hop]
    D[dig] --> NAME[name to address]
    C[curl] --> APP[application response and timing]
```

Each tool answers one question; none answers all of them.

## Commands

### Reachability with numbers

```bash
ping -c 2 -W 2 1.1.1.1
```

```text
--- 1.1.1.1 ping statistics ---
2 packets transmitted, 2 received, 0% packet loss, time 1001ms
rtt min/avg/max/mdev = 35.067/52.123/69.180/17.056 ms
```

Line by line: zero loss and an average of 52 ms. The `mdev` of 17 ms is the jitter; a high `mdev` with low average points at congestion rather than distance.

### Path, where hops hide

```bash
traceroute -n -m 4 -q 1 1.1.1.1
```

```text
traceroute to 1.1.1.1 (1.1.1.1), 4 hops max, 60 byte packets
 1  172.17.0.1  0.725 ms
 2  *
 3  *
 4  *
```

Line by line: the first hop answered, the rest did not. `*` means no ICMP was returned for that probe, which may be a router configured not to answer, or real loss. `mtr` resolves the ambiguity by sending continuously.

### Continuous path statistics

```bash
mtr -r -c 2 -n 1.1.1.1
```

```text
HOST: f9ec609cce6e                Loss%   Snt   Last   Avg  Best  Wrst StDev
  1.|-- 172.17.0.1                 0.0%     2    0.2   1.3   0.2   2.4   1.6
  2.|-- 1.1.1.1                    0.0%     2   26.0  37.0  26.0  48.0  15.5
```

Line by line: loss and latency per hop. Zero loss at the last hop with high latency means distance or congestion, not a broken path.

### The application's own timing

```bash
curl -sS -o /dev/null -w 'code=%{http_code} dns=%{time_namelookup} connect=%{time_connect} tls=%{time_appconnect} total=%{time_total}\n' https://example.com
```

```text
code=200 dns=0.001966 connect=0.064113 tls=0.144314 total=0.201781
```

Line by line: DNS took 2 ms, TCP connect 64 ms, TLS to 144 ms, total 202 ms, and the status was 200. If `dns` dominates, the resolver is the problem; if `connect` does, the path or the server's accept queue; if `tls` does, key exchange or CPU.

## Files and configuration

| Tool | Package (Debian) |
|---|---|
| `ping` | `iputils-ping` |
| `traceroute` | `traceroute` |
| `mtr` | `mtr-tiny` |
| `dig` | `bind9-dnsutils` |
| `curl` | `curl` |

## Guided walkthrough

1. Ping and read jitter.

   ```bash
   ping -c 4 -W 2 1.1.1.1 | tail -2
   ```

2. Trace with a small hop limit and no name resolution.

   ```bash
   traceroute -n -m 5 -q 1 1.1.1.1
   ```

3. Get the same path as statistics.

   ```bash
   mtr -r -c 3 -n 1.1.1.1 | head -5
   ```

4. Break the timing down for a name and an IP.

   ```bash
   curl -sS -o /dev/null -w 'dns=%{time_namelookup} connect=%{time_connect} total=%{time_total} code=%{http_code}\n' https://example.com
   curl -sS -o /dev/null -w 'connect=%{time_connect} total=%{time_total} code=%{http_code}\n' -k https://1.1.1.1 2>/dev/null | head -1
   ```

## Common mistakes

### "Ping works, so the network is fine"

Cause: it is the first test.

Fix: ping tests ICMP to a host. A service can be down, a port filtered, or DNS wrong while ping succeeds.

### Reading `*` as packet loss

Cause: traceroute shows it that way.

Fix: routers rate-limit ICMP. Use `mtr` over time; loss at an intermediate hop that does not continue to later hops is cosmetic.

### Timing measured with `time curl`

Cause: it is simple.

Fix: it includes shell startup and cannot separate phases. Use `-w`.

### Testing only the IP when the complaint is about a name

Cause: it removes a variable.

Fix: that is useful, but test both and compare; the difference is the answer.

## Security notes

- ICMP is often filtered inbound, which is why ping failure is not proof of anything.
- Traceroute reveals topology; some environments block it deliberately.
- `curl -k` disables certificate validation; never use it as a habit.
- Response timings are a side channel: very precise measurements can reveal network structure.

## Who uses this

- System administrators: reachability and latency.
- DevOps engineers: health checks and CDN timing.
- Network engineers: paths and loss.
- Security practitioners: connectivity testing under restrictions.
- Support staff: which test to run next.

## Debian and RHEL differences

| Item | Debian family | RHEL family |
|---|---|---|
| `dig` | `bind9-dnsutils` | `bind-utils` |
| `mtr` | `mtr-tiny` | `mtr` |
| `ping` | `iputils-ping` | `iputils` |

## Exercises

**Beginner.** Name what each of the five tools proves and one thing it cannot prove.

**Intermediate.** Use curl's timing to attribute 300 ms of latency to a phase, and explain how you would confirm it.

**Challenge.** A user reports "the site is slow" from one office only. Write the test sequence that separates DNS, path and application, using these five tools.

## Knowledge check

1. What does ping prove?
2. What does `*` in traceroute mean?
3. What does `mtr` add?
4. Which curl phase would you check first for a slow first byte?
5. Why is `curl -k` risky as a habit?

## Summary and further reading

Five tools, five questions: reachability, path, path statistics, names, application behaviour and timing. Pick the tool from the question, and read numbers rather than impressions.

- `man 8 ping`, `man 8 traceroute`, `man 8 mtr`, `man 1 dig`, `man 1 curl`
- `man 3 curl_easy_getinfo` for the timing variables

## Navigation

Previous: [ip and ss](12-ip-and-ss.md)
Next: [tcpdump](14-tcpdump.md)
Module: [Module 09 overview](README.md)
