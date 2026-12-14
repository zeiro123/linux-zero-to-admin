---
title: A network troubleshooting method
module: 09
lesson: 18
difficulty: intermediate
time: 30 minutes
prerequisites: [09-17]
---

# A network troubleshooting method

| | |
|---|---|
| Difficulty | Intermediate |
| Estimated time | 30 minutes |
| Prerequisites | Lesson 09.17 |

## What you will be able to do

- Apply a repeatable sequence that isolates the failing layer.
- Separate DNS, routing, filtering and application faults with evidence.
- Document findings so the next person does not repeat the work.
- Avoid the four habits that make network faults take hours.

## Why it matters

The tools are in the previous lessons; this one is the order to use them in. Most slow diagnoses are not missing knowledge but a missing sequence: someone restarts a service before checking whether the name resolves.

## In plain language

Start at the bottom and work up: link, address, route, name, port, application. At each step, ask a question and get evidence, rather than guessing.

## Technically

Bottom-up when the fault could be local; top-down when only one application is affected. Either way, the split tests matter: same name from a different host, same host to a different name, IP instead of name, another port on the same server.

| Symptom | First test | Likely layer |
|---|---|---|
| `Network is unreachable` | `ip route` | 3, local |
| `Connection timed out` | `tcpdump`, `ss` | 3-4, filtering |
| `Connection refused` | `ss -tlnp` on server | 4, not listening |
| Name fails, IP works | `getent hosts` | resolution |
| Works locally, not remotely | bind address, firewall | 4-7 |

## Diagram

```mermaid
flowchart TD
    A[Complaint] --> B{Link up?}
    B -->|no| L2[Layer 1-2]
    B -->|yes| C{Address and route?}
    C -->|no| L3[Layer 3]
    C -->|yes| D{Name resolves?}
    D -->|no| DNS[Resolution]
    D -->|yes| E{Port answers?}
    E -->|no| L4[Layer 4 or filter]
    E -->|yes| L7[Application]
```

Each step has one command and one question.

## Commands

### The sequence, with real expectations

```bash
ip -brief addr
ip route get 1.1.1.1
getent hosts example.com
ss -tlnp | grep 443
curl -sS -o /dev/null -w '%{http_code} %{time_total}\n' https://example.com
```

```text
1.1.1.1 via 172.17.0.1 dev eth0 src 172.17.0.2 uid 0
172.66.147.243  example.com
code=200 dns=0.001966 connect=0.064113 tls=0.144314 total=0.201781
```

Line by line: address, route decision, name resolution, listening socket, application response. Five commands in a fixed order cover most complaints; the output of each tells you whether to continue or stop.

## Files and configuration

| Evidence | Where |
|---|---|
| Link state | `ip -brief link`, `ethtool` |
| Addresses | `ip -brief addr` |
| Route decision | `ip route get` |
| Name resolution | `getent hosts`, `resolvectl` |
| Sockets | `ss -tlnp` |
| Packets | `tcpdump` |
| Kernel errors | `dmesg` |

## Guided walkthrough

1. Reproduce a failure deliberately, then diagnose it in order.

   ```bash
   sudo ip route del default; ip route get 1.1.1.1; ping -c 1 -W 1 1.1.1.1
   sudo ip route add default via 172.17.0.1
   ```

2. Remove a name and observe the split.

   ```bash
   getent hosts doesnotexist.test 2>&1 | head -2; dig +short doesnotexist.test 2>&1 | head -2
   ```

3. Fill in the symptom table for three failures you have seen.

4. Write the ticket: symptom, test, evidence, cause, fix. No adjectives.

## Common mistakes

### Restarting before testing

Cause: it sometimes works.

Fix: evidence first. A restart destroys the state that would have explained the fault.

### Testing only from the failing host

Cause: it is where the complaint is.

Fix: the split test (another host, another name, IP versus name) is usually what isolates the cause.

### Accepting "it is the network" from an application team

Cause: it is plausible.

Fix: `ss -tlnp` on the server settles whether anything is listening.

### No record of what was changed

Cause: it feels like overhead.

Fix: a change log is what makes the second incident fast.

## Security notes

- A sudden routing or DNS change across many hosts is a compromise indicator, not a config drift.
- Troubleshooting often requires privilege; capture and change logs are evidence if something goes wrong.
- Do not disable a firewall to "test" on a production host; add a scoped rule.
- Credentials in a capture or a `curl -v` transcript are a leak; scrub before attaching.

## Who uses this

- System administrators: the daily method.
- DevOps engineers: incident response.
- Network engineers: the layer discipline.
- Security practitioners: distinguishing attack from fault.
- Support staff: knowing when to escalate with evidence.

## Debian and RHEL differences

| Item | Debian family | RHEL family |
|---|---|---|
| `ss`, `ip` | iproute2 | iproute2 |
| Firewall inspection | `nft list ruleset` | `firewall-cmd --list-all` |
| Resolver state | `resolvectl` | `resolvectl` |

## Exercises

**Beginner.** Write the six checks in order with the command for each.

**Intermediate.** Given "connection timed out" from one host only, design three split tests and what each would rule out.

**Challenge.** Take a real fault you have seen and write the incident record: symptom, evidence per layer, cause, fix, prevention.

## Knowledge check

1. What is the order of the six checks?
2. What does "network unreachable" tell you?
3. Which tool separates DNS from routing?
4. Why avoid restarting first?
5. What makes an incident record useful?

## Summary and further reading

A fixed sequence beats intuition: link, address, route, name, port, application, with a split test at each uncertainty. Record the evidence so the next incident is shorter.

- `man 8 ip`, `man 8 ss`, `man 8 tcpdump`
- `man 1 journalctl`

## Navigation

Previous: [Bonding, VLANs and bridges](17-bonding-vlans-and-bridges.md)
Next: [Module 10: Remote access](../10-remote-access/README.md)
Module: [Module 09 overview](README.md)
