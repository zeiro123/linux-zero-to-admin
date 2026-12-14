---
title: Bonding, VLANs and bridges
module: 09
lesson: 17
difficulty: advanced
time: 30 minutes
prerequisites: [09-16]
---

# Bonding, VLANs and bridges

| | |
|---|---|
| Difficulty | Advanced |
| Estimated time | 30 minutes |
| Prerequisites | Lesson 09.16 |

## What you will be able to do

- Explain link aggregation modes and when each applies.
- Create a VLAN interface and a Linux bridge.
- Combine a bond, a VLAN and a bridge in the right order.
- Test a failover without taking the host down.

## Why it matters

These three are how Linux hosts join virtualisation, storage and switching infrastructure. Order of layering matters: a bridge on top of a bond on top of two physical links behaves differently from the reverse, and only one of them works.

## In plain language

A bond makes several links look like one. A VLAN tags traffic so one link can carry several networks. A bridge connects interfaces at layer 2 so virtual machines can share a physical one.

## Technically

| Bond mode | Behaviour |
|---|---|
| `balance-rr` | Round robin |
| `active-backup` | One active, failover |
| `802.3ad` | LACP, needs switch support |
| `balance-xor` | Hash by flow |

`active-backup` needs no switch configuration, which is why it is the safe default. `802.3ad` gives more throughput but requires LACP on the switch.

VLAN interfaces are `eth0.20` for 802.1Q tag 20. Bridges (`br0`) learn MAC addresses and forward frames between ports, which is how a VM gets its own LAN presence.

## Diagram

```mermaid
flowchart TD
    B["br0 bridge"] --> V["bond0.20 VLAN"]
    V --> BD["bond0 active-backup"]
    BD --> P1[eth0]
    BD --> P2[eth1]
```

Bridge on VLAN on bond on physical links.

## Commands

### The three objects, created

```bash
ip link add bond0 type bond mode active-backup
ip link add link bond0 name bond0.20 type vlan id 20
ip link add br0 type bridge
ip -d link show bond0 | head -3
```

```text
5: bond0: <BROADCAST,MULTICAST,MASTER> mtu 1500 qdisc noop state DOWN mode DEFAULT
    bond mode active-backup miimon 0 updelay 0 downdelay 0 peer_notify_delay 0 use_carrier 1
```

Line by line: `mode active-backup` is confirmed in the detailed output. `miimon 0` means link monitoring is off, which is the default when you do not set it: with `miimon` at 0 the bond will not fail over on link loss, so a real configuration sets `miimon=100`.

### What the kernel recorded for the others

```text
4: br0.20@br0: <BROADCAST,MULTICAST> mtu 1500 qdisc noop state DOWN
    vlan protocol 802.1Q id 20 <REORDER_HDR>
3: br0: <BROADCAST,MULTICAST,UP,LOWER_UP> mtu 1500
    bridge forward_delay 1500 hello_time 200 max_age 2000 ageing_time 30000 stp_state 0
```

Line by line: the VLAN shows tag 20 and 802.1Q; the bridge shows STP disabled (`stp_state 0`) and a 300-second ageing time for learned addresses. STP off is fine on a simple topology and dangerous with loops.

## Files and configuration

| Item | Purpose |
|---|---|
| `/proc/net/bonding/bond0` | Bond status and active slave |
| `/sys/class/net/bonding_masters` | Existing bonds |
| `bridge link show` | Bridge ports |
| `bridge fdb show` | Learned MACs |
| `networkctl` / netplan | Persistence |

## Guided walkthrough

1. Create a bond with monitoring, add two slaves.

   ```bash
   sudo ip link add bond0 type bond mode active-backup miimon 100
   sudo ip link set eth1 down; sudo ip link set eth1 master bond0
   ```

2. Check which slave is active.

   ```bash
   cat /proc/net/bonding/bond0 | grep -E 'Active Slave|Slave Interface|MII Status'
   ```

3. Fail the active link and watch failover.

   ```bash
   sudo ip link set eth1 down; sleep 1; cat /proc/net/bonding/bond0 | grep 'Active Slave'
   ```

4. Add a VLAN and a bridge on top.

   ```bash
   sudo ip link add link bond0 name bond0.20 type vlan id 20
   sudo ip link add br0 type bridge; sudo ip link set bond0.20 master br0
   ip -d link show br0 | head -2
   ```

## Common mistakes

### Bond without a monitoring interval

Cause: the mode was set, so it looks configured.

Fix: set `miimon` (or `arp_interval`); without it failover does not happen.

### `802.3ad` without switch LACP

Cause: it promises more bandwidth.

Fix: the bond stays down or one link carries everything. Confirm switch configuration first.

### Bridge on top of untagged links

Cause: it works on a flat network.

Fix: tag first if the switch expects tags; order is bridge over VLAN over bond.

### VLAN interface not up

Cause: creating it does not enable it.

Fix: `ip link set bond0.20 up`, and the same for the bridge.

## Security notes

- A single flat bridge connects everything; VLAN separation with a misconfigured bridge is no separation at all.
- STP disabled with redundant links causes broadcast storms that take down the segment.
- Bond failover can hide a failing cable until the second link fails.
- Bridges forward unknown unicast everywhere, which is why monitoring ports see interesting traffic.

## Who uses this

- System administrators: virtualisation hosts.
- DevOps engineers: hypervisor and container networking.
- Network engineers: LACP and trunk configuration.
- Security practitioners: segmentation that depends on VLANs.
- Support staff: "the VM has no network" after a bridge change.

## Debian and RHEL differences

| Item | Debian family | RHEL family |
|---|---|---|
| Persistence | netplan or ifupdown | NetworkManager |
| `bonding` module | `modprobe bonding` | `modprobe bonding` |
| Teaming | `teamd` legacy | `teamd` legacy |

## Exercises

**Beginner.** Name two bond modes and the switch requirement for each.

**Intermediate.** Create a bond with `miimon 100`, fail one slave and show the active slave changed.

**Challenge.** Design networking for a host running ten VMs on two tagged VLANs with redundant links: draw the layering, name each object, and state where a loop could occur.

## Knowledge check

1. What does a bond present to the system?
2. Which mode needs no switch configuration?
3. What does tag 20 mean on `eth0.20`?
4. What does a bridge do that a bond does not?
5. What happens without `miimon`?

## Summary and further reading

Bonds aggregate, VLANs tag, bridges switch at layer 2. Layer them bridge over VLAN over bond, and set monitoring or failover will not happen.

- `man 8 ip-link`, `man 5 systemd.netdev`
- `man 8 bridge`, `man 5 bonding`

## Navigation

Previous: [netplan and systemd-networkd](16-netplan-systemd-networkd.md)
Next: [A network troubleshooting method](18-network-troubleshooting-method.md)
Module: [Module 09 overview](README.md)
