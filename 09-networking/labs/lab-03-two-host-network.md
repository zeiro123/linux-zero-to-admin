# Lab 03: Build a two-host network with a router

| | |
|---|---|
| Module | 09 |
| Time | 35 minutes |
| Environment | Container with `--privileged`, or three VMs |

## Goal

Build two hosts and a router, prove the packets flow, and capture them.

## Tasks

1. Create three network namespaces: `ns1`, `ns2`, `rtr`.
2. Connect `ns1` to `rtr` with a veth pair, and `ns2` to `rtr` with another.
3. Address them `10.0.1.1/24`, `10.0.2.1/24`, and the router `10.0.1.254`, `10.0.2.254`.
4. Prove that `ns1` cannot reach `ns2` yet, and read the error.
5. Enable forwarding on the router and add default routes on both hosts.
6. Prove reachability, show the neighbour entry, and capture the ICMP exchange on the router.
7. Remove the default route from `ns1` and show the error returns.

## Hints

<details>
<summary>Hint 1</summary>

`ip -n NS ...` works for `ip` subcommands only; run other programs with `ip netns exec NS ...`.

</details>

<details>
<summary>Hint 2</summary>

`sysctl -w net.ipv4.ip_forward=1` inside the router namespace enables forwarding there.

</details>

<details>
<summary>Hint 3</summary>

`ip netns exec rtr tcpdump -i r1 -nn icmp` captures on the router's first link.

</details>

## Verification

```bash
ip netns exec ns1 ping -c 2 -W 2 10.0.2.1
ip netns exec ns1 ip neigh
ip netns exec rtr tcpdump -i r1 -nn -c 4 icmp
```

Expected: two replies, a `REACHABLE` neighbour entry for `10.0.1.254`, and an ICMP request/reply pair per ping.

## Solution

```bash
ip netns add ns1; ip netns add ns2; ip netns add rtr
ip link add v1 type veth peer name r1; ip link add v2 type veth peer name r2
ip link set v1 netns ns1; ip link set r1 netns rtr
ip link set v2 netns ns2; ip link set r2 netns rtr
ip -n ns1 addr add 10.0.1.1/24 dev v1; ip -n ns1 link set v1 up; ip -n ns1 link set lo up
ip -n ns2 addr add 10.0.2.1/24 dev v2; ip -n ns2 link set v2 up; ip -n ns2 link set lo up
ip -n rtr addr add 10.0.1.254/24 dev r1; ip -n rtr link set r1 up; ip -n rtr link set lo up
ip -n rtr addr add 10.0.2.254/24 dev r2; ip -n rtr link set r2 up
ip netns exec ns1 ping -c 1 -W 1 10.0.2.1        # Network is unreachable
ip netns exec rtr sysctl -qw net.ipv4.ip_forward=1
ip -n ns1 route add default via 10.0.1.254; ip -n ns2 route add default via 10.0.2.254
ip netns exec ns1 ping -c 2 -W 2 10.0.2.1
ip netns exec ns1 ip neigh
ip netns exec rtr timeout 6 tcpdump -i r1 -nn -c 4 icmp &
sleep 1; ip netns exec ns1 ping -c 2 -W 1 10.0.2.1 >/dev/null; sleep 3
```

## Cleanup

```bash
ip netns del ns1; ip netns del ns2; ip netns del rtr
```
