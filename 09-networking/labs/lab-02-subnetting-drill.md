# Lab 02: Subnetting drill with ipcalc

| | |
|---|---|
| Module | 09 |
| Time | 30 minutes |
| Environment | Any Linux shell with `ipcalc` |

## Goal

Compute ten subnets by hand, then check every answer with `ipcalc`.

## Setup

```bash
sudo apt-get install -y ipcalc 2>/dev/null || sudo dnf install -y ipcalc
```

## Tasks

For each address, write down network, mask, broadcast, usable range and host count before running anything.

1. `192.168.10.37/26`
2. `10.20.30.200/25`
3. `172.16.5.9/20`
4. `203.0.113.130/27`
5. `10.0.0.14/30`
6. `198.51.100.77/28`
7. `192.168.1.1/24`
8. `10.10.0.1/8`
9. `172.31.255.250/21`
10. `100.64.12.9/22`

Then split `10.1.0.0/22` into four equal subnets and list them.

## Hints

<details>
<summary>Hint 1</summary>

Host bits are 32 minus the prefix; total addresses are 2 to that power.

</details>

<details>
<summary>Hint 2</summary>

Usable is total minus two, except `/31` and `/32`.

</details>

<details>
<summary>Hint 3</summary>

`ipcalc -n -b ADDRESS/PREFIX` prints network, mask, range and broadcast.

</details>

## Verification

```bash
for c in 192.168.10.37/26 10.20.30.200/25 172.16.5.9/20 203.0.113.130/27 10.0.0.14/30 \
         198.51.100.77/28 192.168.1.1/24 10.10.0.1/8 172.31.255.250/21 100.64.12.9/22; do
  echo "== $c"; ipcalc -n -b "$c" | grep -E 'Network|HostMin|HostMax|Broadcast|Hosts'
done
```

Expected: every row matches your written answer. Any mismatch is the lesson.

## Solution

| Given | Network | Broadcast | Usable | Hosts |
|---|---|---|---|---|
| 192.168.10.37/26 | 192.168.10.0/26 | .63 | .1 to .62 | 62 |
| 10.20.30.200/25 | 10.20.30.128/25 | .255 | .129 to .254 | 126 |
| 172.16.5.9/20 | 172.16.0.0/20 | 172.16.15.255 | .0.1 to .15.254 | 4094 |
| 203.0.113.130/27 | 203.0.113.128/27 | .159 | .129 to .158 | 30 |
| 10.0.0.14/30 | 10.0.0.12/30 | .15 | .13 to .14 | 2 |
| 198.51.100.77/28 | 198.51.100.64/28 | .79 | .65 to .78 | 14 |
| 192.168.1.1/24 | 192.168.1.0/24 | .255 | .1 to .254 | 254 |
| 10.10.0.1/8 | 10.0.0.0/8 | 10.255.255.255 | 10.0.0.1 to 10.255.255.254 | 16777214 |
| 172.31.255.250/21 | 172.31.248.0/21 | 172.31.255.255 | .248.1 to .255.254 | 2046 |
| 100.64.12.9/22 | 100.64.12.0/22 | 100.64.15.255 | .12.1 to .15.254 | 1022 |

Four subnets from `10.1.0.0/22`: `10.1.0.0/24`, `10.1.1.0/24`, `10.1.2.0/24`, `10.1.3.0/24`.
