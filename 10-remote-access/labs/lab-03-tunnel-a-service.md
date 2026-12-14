# Lab 03: Reach a service through an SSH tunnel

| | |
|---|---|
| Module | 10 |
| Time | 25 minutes |
| Environment | Two hosts, or one host with two interfaces |

## Goal

Reach a loopback-only service through a local forward, then through a SOCKS proxy, and prove where each listens.

## Tasks

1. Start a service bound to `127.0.0.1` only on the server.
2. Prove it is not reachable from the client directly.
3. Open a local forward and prove it is reachable through the tunnel.
4. Show, with `ss` on both sides, which process listens where.
5. Open a dynamic forward and fetch the same service through SOCKS.
6. Close both and confirm the ports are gone.

## Hints

<details>
<summary>Hint 1</summary>

`python3 -m http.server 9000 --bind 127.0.0.1` gives a loopback-only listener.

</details>

<details>
<summary>Hint 2</summary>

`-f -N` backgrounds a tunnel with no command; add `ExitOnForwardFailure yes`.

</details>

<details>
<summary>Hint 3</summary>

`curl --socks5 127.0.0.1:1080 URL` uses the dynamic forward.

</details>

## Verification

```bash
curl -sS -o /dev/null -w '%{http_code}\n' --max-time 3 http://SERVER:9000/ || echo "direct: unreachable"
curl -sS -o /dev/null -w '%{http_code}\n' http://127.0.0.1:8081/
curl -sS -o /dev/null -w '%{http_code}\n' --socks5 127.0.0.1:1080 http://127.0.0.1:9000/
ss -tln | grep -E '8081|1080'
```

Expected: the direct attempt fails, both tunnelled attempts return 200, and the listeners appear only on the client.

## Solution

```bash
# server
python3 -m http.server 9000 --bind 127.0.0.1 >/dev/null 2>&1 &
# client
ssh -f -N -L 8081:127.0.0.1:9000 SERVER
curl -sS -o /dev/null -w 'local=%{http_code}\n' http://127.0.0.1:8081/
ssh -f -N -D 1080 SERVER
curl -sS -o /dev/null -w 'socks=%{http_code}\n' --socks5 127.0.0.1:1080 http://127.0.0.1:9000/
ss -tln | grep -E '8081|1080'
pkill -f 'ssh -f -N'; pkill -f 'http.server 9000'
```

## Cleanup

```bash
pkill -f 'ssh -f -N' 2>/dev/null; pkill -f 'http.server 9000' 2>/dev/null
```
