# Lab 04: Capture and read a TCP handshake

| | |
|---|---|
| Module | 09 |
| Time | 30 minutes |
| Environment | Any Linux host with `tcpdump` and `python3` |

## Goal

Produce a capture, read the handshake from it, and prove the connection states with `ss`.

## Tasks

1. Start a listener on port 8000.
2. Capture three packets to that port.
3. Make one request and stop the capture.
4. Identify SYN, SYN-ACK and ACK, and read the sequence numbers.
5. Save a capture to a file, reload it, and count SYN packets.
6. Show `LISTEN`, `ESTAB` and `TIME-WAIT` for the same service.

## Hints

<details>
<summary>Hint 1</summary>

`tcpdump -i lo -nn -c 3 'tcp port 8000'` captures loopback only.

</details>

<details>
<summary>Hint 2</summary>

Add `-S` to see absolute sequence numbers rather than relative ones.

</details>

<details>
<summary>Hint 3</summary>

`ss -tan state established '( sport = :8000 )'` filters one side.

</details>

## Verification

```bash
tcpdump -r /tmp/lab4.pcap -nn -S | head -6
ss -tan | grep 8000 | head -4
```

Expected: the three handshake packets with absolute sequence numbers, then sockets in at least two states.

## Solution

```bash
cd /tmp && python3 -m http.server 8000 >/dev/null 2>&1 &
sleep 1
sudo timeout 10 tcpdump -i lo -nn -S -c 3 -w /tmp/lab4.pcap 'tcp port 8000' &
sleep 1; curl -sS -o /dev/null http://127.0.0.1:8000/; sleep 2
tcpdump -r /tmp/lab4.pcap -nn -S
ss -tan | grep 8000
sudo tcpdump -r /tmp/lab4.pcap -nn 'tcp[tcpflags] & tcp-syn != 0' | wc -l
pkill -f "http.server 8000"
```

The SYN count is 2 because both the SYN and the SYN-ACK have the bit set.

## Cleanup

```bash
rm -f /tmp/lab4.pcap; pkill -f "http.server 8000" 2>/dev/null
```
