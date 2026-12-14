# Module 09 solutions

Worked answers, in the order of `exercises.md`.

## Beginner

**1.** `ip addr`: layer 3; `ip neigh`: layer 2 (ARP/NDP); `ss`: layer 4; `curl`: layer 7.

**2.** The host has a cached ARP entry for `10.0.1.254` on interface `v1`, confirmed recently.

**3.** Read from `ip -brief addr`, then compute the network and broadcast with `ipcalc -n -b`.

**4.** It is visible to anyone on the segment and trivially spoofed; filtering by MAC is convenience, not control.

**5.** Discover, Offer, Request, Acknowledge.

## Intermediate

**6.** `10.1.0.0/24`, `10.1.1.0/24`, `10.1.2.0/24`, `10.1.3.0/24`; verify each with `ipcalc -n`.

**7.** `[S]` SYN, `[S.]` SYN-ACK, `[.]` ACK, with sequence numbers one apart on the acknowledgement.

**8.** `Established` is a live conversation; `TIME-WAIT` is a closed one held for the timeout to avoid confusing late packets. Many `TIME-WAIT` sockets are normal.

**9.** `prerouting ... dnat to ADDR:PORT` and `postrouting ... masquerade`; prove with `curl` to the router's address and port, and note `ss` on the server shows the router as peer.

**10.** `getent hosts NAME` returns the hosts value while `dig +short NAME` returns the DNS value; `getent` follows nsswitch order.

## Challenge

**11.** Check `ip -brief addr` for the `169.254` address, then determine whether an address was ever offered: server reachable, relay configured, pool exhausted, or two servers conflicting. Most likely: no DHCP server reachable on the segment, or the pool is exhausted.

**12.** Compare routes and source addresses on both paths, check bind address with `ss -tlnp`, and check firewall rules for the VPN range. Most likely: the service is bound to the LAN address only, or the firewall allows only the LAN subnet.

**13.** `10.1.0.0/23`, `10.1.2.0/23`, `10.1.4.0/23`, each supporting 510 hosts and summarisable into `10.1.0.0/21`.

**14.** Capture with `tcpdump -w` on the server's interface using a filter for the service port and a rotating file size; look for SYN retransmissions, zero-window advertisements, and RST after data, each pointing at a different cause.

## Quiz answers

1. 32 bits.
2. `10.0.0.0/8`, `172.16.0.0/12`, `192.168.0.0/16`.
3. 26 network bits, 6 host bits.
4. The loopback address, `127.0.0.0/8`.
5. No DHCP server answered, so the host self-assigned.
6. Six.
7. `/dev/nvme0n1p1`.
8. Filesystem UUID is stable; device names depend on discovery order.
9. 62.
10. Two.
11. Each added prefix bit halves the address space.
12. The next hop's MAC address.
13. The destination address is unreachable because no route matches.
14. Rewrites the source address of outgoing packets.
15. Rewrites the destination, enabling port forwarding.
16. It must have forwarding enabled.
17. UDP has no handshake, ordering or retransmission.
18. Normal; the kernel holds closed connections for a timeout.
19. It changes the resolution order, for example `hosts: files dns`.
20. `files` in nsswitch means `/etc/hosts` is consulted before DNS.
