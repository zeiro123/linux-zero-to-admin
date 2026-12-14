# Lab 01: Address and route a host by hand

| | |
|---|---|
| Module | 09 |
| Time | 25 minutes |
| Environment | VM, or a container with `--privileged` and `iproute2` |

## Goal

Bring an interface up, give it an address, add a route and prove reachability, without any network manager.

## Tasks

1. Create a dummy interface, or use a spare one.
2. Assign `10.77.0.10/24` and bring it up.
3. Prove the address and the connected route.
4. Ask the kernel how it would reach `10.77.0.99` and `1.1.1.1`.
5. Add a default route for the dummy interface and observe what changes in the decision.
6. Remove everything.

## Hints

<details>
<summary>Hint 1</summary>

`ip link add dummy0 type dummy` creates an interface with no hardware.

</details>

<details>
<summary>Hint 2</summary>

Assigning an address creates the connected route automatically.

</details>

<details>
<summary>Hint 3</summary>

`ip route get` shows the gateway, device and source address chosen.

</details>

## Verification

```bash
ip -brief addr show dummy0
ip route | grep 10.77
ip route get 10.77.0.99
ip route get 1.1.1.1
```

Expected: the address, a `10.77.0.0/24` connected route, a direct decision for the local address, and the existing default route for the internet address until you add another.

## Solution

```bash
sudo ip link add dummy0 type dummy
sudo ip addr add 10.77.0.10/24 dev dummy0
sudo ip link set dummy0 up
ip -brief addr show dummy0
ip route | grep 10.77
ip route get 10.77.0.99
ip route add default via 10.77.0.1 dev dummy0
ip route get 1.1.1.1
```

## Cleanup

```bash
sudo ip route del default via 10.77.0.1 dev dummy0 2>/dev/null
sudo ip link del dummy0
```
