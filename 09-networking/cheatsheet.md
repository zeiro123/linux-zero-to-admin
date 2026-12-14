# Module 09 cheat sheet

One page for revision. Every command here is taught in module 09.

## Addresses and links

```bash
ip -brief addr            ip -brief link          ip addr add 10.0.0.5/24 dev eth0
ip link set eth0 up       ip -d link show eth0    ethtool eth0
ipcalc -n -b 192.168.10.37/26
```

## Neighbours and routes

```bash
ip neigh                  ip neigh flush dev eth0
ip route                  ip route add default via GW
ip route add 10.0.0.0/8 via GW      ip route get 1.1.1.1
sysctl net.ipv4.ip_forward
```

## Sockets

```bash
ss -tulpn                 ss -tan                 ss -s
ss -tan state established '( sport = :443 )'
ss -tlnp | grep :80
```

## Names

```bash
getent hosts NAME         dig +short NAME         dig +trace NAME
dig +noall +answer NAME A
resolvectl status         cat /etc/resolv.conf    grep hosts /etc/nsswitch.conf
```

## Diagnostics

```bash
ping -c 4 HOST            traceroute -n -m 5 HOST mtr -r -c 5 -n HOST
curl -sS -o /dev/null -w 'dns=%{time_namelookup} connect=%{time_connect} tls=%{time_appconnect} total=%{time_total} code=%{http_code}\n' URL
curl -I URL               curl -v URL
```

## Capture

```bash
tcpdump -i any -nn -c 20 'tcp port 443'
tcpdump -i eth0 -nn -s 0 -w /tmp/c.pcap 'not port 22'
tcpdump -r /tmp/c.pcap -nn -S
tcpdump -i any -nn 'tcp[tcpflags] & tcp-syn != 0'
```

## NAT and filtering

```bash
nft list ruleset
nft add table ip nat
nft 'add chain ip nat prerouting { type nat hook prerouting priority -100; }'
nft add rule ip nat prerouting iif eth0 tcp dport 8080 dnat to 10.0.0.5:80
nft add rule ip nat postrouting oif eth1 masquerade
```

## Managers

```bash
nmcli device status       nmcli device show eth0        nmcli connection show
nmcli connection add type ethernet con-name X ifname eth0 ipv4.method manual \
  ipv4.addresses 10.0.0.5/24 ipv4.gateway 10.0.0.1 ipv4.dns 10.0.0.53
netplan try               netplan apply                 networkctl status
```

## Bonding, VLANs, bridges

```bash
ip link add bond0 type bond mode active-backup miimon 100
ip link add link bond0 name bond0.20 type vlan id 20
ip link add br0 type bridge
cat /proc/net/bonding/bond0     bridge link show      bridge fdb show
```
