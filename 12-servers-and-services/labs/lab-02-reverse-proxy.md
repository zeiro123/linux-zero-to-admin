# Lab 02: Put an application behind a reverse proxy

| | |
|---|---|
| Module | 12 |
| Time | 30 minutes |
| Environment | Any Linux host with nginx and python3 |

## Goal

Proxy a backend, preserve the client address, then break the backend and explain the 502 from the log alone.

## Tasks

1. Start a backend on `127.0.0.1:9000`.
2. Proxy it on port 8081 with `Host`, `X-Real-IP` and `X-Forwarded-For`.
3. Prove 200 and show the headers reaching the backend.
4. Kill the backend, prove 502, and quote the log line naming the cause.
5. Add `proxy_next_upstream` and a second backend, then prove failover.

## Hints

<details>
<summary>Hint 1</summary>

`python3 -m http.server 9000 --bind 127.0.0.1` gives a quiet backend.

</details>

<details>
<summary>Hint 2</summary>

The error log, not the access log, names the upstream failure.

</details>

<details>
<summary>Hint 3</summary>

`proxy_next_upstream error timeout;` retries the next server in an `upstream` block.

</details>

## Verification

```bash
curl -sS -o /dev/null -w 'up=%{http_code}\n' http://127.0.0.1:8081/
pkill -f 'http.server 9000'; sleep 1
curl -sS -o /dev/null -w 'down=%{http_code}\n' http://127.0.0.1:8081/
tail -1 /var/log/nginx/error.log
```

Expected: `up=200` then `down=502` with `connect() failed (111: Connection refused)` in the log.

## Solution

```bash
python3 -m http.server 9000 --bind 127.0.0.1 >/dev/null 2>&1 &
sudo tee /etc/nginx/sites-available/proxy >/dev/null <<'EOF'
upstream app { server 127.0.0.1:9000; server 127.0.0.1:9001; }
server {
    listen 8081;
    location / {
        proxy_pass http://app;
        proxy_next_upstream error timeout http_502;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
    }
}
EOF
sudo ln -sf /etc/nginx/sites-available/proxy /etc/nginx/sites-enabled/
sudo nginx -t && sudo nginx -s reload
```

## Cleanup

```bash
sudo rm -f /etc/nginx/sites-enabled/proxy /etc/nginx/sites-available/proxy; pkill -f 'http.server 9000'; sudo nginx -s reload
```
