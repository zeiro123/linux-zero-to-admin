# Module 09 exercises

Three tiers. Attempt each before reading `solutions.md`.

## Beginner

1. Name the layer for `ip addr`, `ip neigh`, `ss` and `curl`.
2. State what `10.0.1.254 dev v1 lladdr f6:c2:... REACHABLE` tells you.
3. Write your host's address, mask, network and broadcast.
4. Explain why a MAC address is not a security credential.
5. List the four DHCP messages.

## Intermediate

6. Split `10.1.0.0/22` into four subnets and verify with `ipcalc`.
7. Capture a TCP handshake and identify each packet by flag.
8. Explain the difference between `Established` and `TIME-WAIT` for a busy server.
9. Show the two nftables rules that make a port forward work, and prove it with curl.
10. Prove that an `/etc/hosts` entry overrides DNS for an application but not for `dig`.

## Challenge

11. A host gets `169.254.x.x` and no internet. Write the diagnosis order and the two most likely causes.
12. A service is reachable from the LAN but not from a VPN client. Write the checks, and name the two most likely causes.
13. Design addressing for three sites of 400 hosts each, non-overlapping and summarisable, and state the prefixes.
14. A web service is slow for 5 percent of connections. Write the capture plan and three signatures that would explain it.
