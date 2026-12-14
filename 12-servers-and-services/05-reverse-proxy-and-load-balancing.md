---
title: Reverse proxy and load balancing
module: 12
lesson: 05
difficulty: intermediate
time: 30 minutes
prerequisites: [12-04]
---

# Reverse proxy and load balancing

| | |
|---|---|
| Difficulty | Intermediate |
| Estimated time | 30 minutes |
| Prerequisites | Lesson 12.04 |

## What you will be able to do

- Put an application behind a proxy and preserve the client's address.
- Reproduce a 502 and read the log line that explains it.
- Choose a balancing method and know what sticky sessions cost.

## Why it matters

A reverse proxy is where TLS, caching, routing and access control usually live. It is also where the most misleading error appears: 502 Bad Gateway, which says nothing about the actual cause until you read the upstream error.

## In plain language

The proxy receives the request and forwards it to an application that may be on another port, host or container. Headers tell the application who the original client was.

## Technically

`proxy_pass http://upstream` forwards. `X-Forwarded-For`, `X-Forwarded-Proto` and `X-Real-IP` preserve the client context. A 502 means the proxy could not complete the request to the upstream: connection refused, timeout, or a protocol error.

Balancing: round robin (default), least connections, IP hash. Sticky sessions are needed by applications that keep state in memory, and are best replaced by shared state.

## Diagram

```mermaid
flowchart LR
    C[client] --> P[nginx :8081]
    P --> U1[app :9000]
    P --> U2[app :9001]
    P -.->|dead upstream| E[502]
```

One backend down should not be visible to clients if health checks and retries are configured.

## Commands

### Up, then down

```bash
curl -sS -o /dev/null -w 'proxy-status=%{http_code}\n' http://127.0.0.1:8081/
```

```text
proxy-status=200
```

```bash
pkill -f "http.server 9000"; sleep 1
curl -sS -o /dev/null -w 'proxy-status=%{http_code}\n' http://127.0.0.1:8081/
tail -1 /var/log/nginx/error.log
```

```text
proxy-status=502
2026/12/14 08:54:41 [error] 2424#2424: *7 connect() failed (111: Connection refused) while connecting to upstream
```

Line by line: the same URL returned 200 while the backend was up and 502 when it was not. The error log names the cause precisely — `Connection refused` — which is the difference between "the proxy is broken" and "the application is not listening".

## Files and configuration

| Item | Purpose |
|---|---|
| `proxy_pass` | Upstream address |
| `proxy_set_header Host` | Preserve the requested hostname |
| `X-Forwarded-For` | Client address chain |
| `upstream` block | Backend pool with options |
| `proxy_next_upstream` | Retry the next backend on failure |

## Guided walkthrough

1. Start a backend and proxy it.

   ```bash
   python3 -m http.server 9000 --bind 127.0.0.1 & sleep 1
   ```

2. Configure the proxy with headers.

   ```text
   location / {
       proxy_pass http://127.0.0.1:9000;
       proxy_set_header Host $host;
       proxy_set_header X-Real-IP $remote_addr;
       proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
       proxy_set_header X-Forwarded-Proto $scheme;
   }
   ```

3. Prove 200, then kill the backend and prove 502 with the log reason.

4. Add a second backend and a retry.

   ```text
   upstream app { server 127.0.0.1:9000; server 127.0.0.1:9001; }
   proxy_next_upstream error timeout http_502;
   ```

## Common mistakes

### 502 treated as a proxy fault

Cause: the proxy is what answered.

Fix: read the error log; nearly always the upstream is not listening or is refusing.

### Application sees `127.0.0.1` as the client

Cause: headers not set.

Fix: `X-Real-IP` and `X-Forwarded-For`, and configure the application to trust them only from the proxy.

### Redirect loops behind a proxy

Cause: the application generates `http://` URLs because it does not know TLS terminated upstream.

Fix: pass `X-Forwarded-Proto` and configure the application's trusted proxy setting.

### Sticky sessions as a design

Cause: it is the quickest fix for lost carts.

Fix: shared session state; stickiness makes scaling and failover fragile.

## Security notes

- Trust forwarded headers only from your own proxy; untrusted clients can spoof `X-Forwarded-For`.
- The proxy is a single point of failure unless it is redundant.
- Rate limiting and request size limits belong here, before the application.
- Proxying to `localhost` avoids exposing the backend; keep it that way.

## Who uses this

- System administrators: front ends for internal apps.
- DevOps engineers: ingress controllers and service routing.
- Network engineers: publishing internal services.
- Security practitioners: header trust and exposure.
- Support staff: 502 triage with evidence.

## Debian and RHEL differences

| Item | Debian family | RHEL family |
|---|---|---|
| nginx | `nginx` | `nginx` |
| HAProxy | `haproxy` | `haproxy` |
| firewalld marks | n/a | `--add-masquerade` for some setups |

## Exercises

**Beginner.** Proxy a local service and prove it with a status code.

**Intermediate.** Reproduce a 502 and quote the exact log line that explains it.

**Challenge.** Design a two-backend deployment with health checks, and state what happens when one backend returns 500 for every request.

## Knowledge check

1. What does 502 mean from a proxy?
2. Which header preserves the client address?
3. Why does TLS termination upstream break redirects?
4. When are sticky sessions necessary?
5. Why trust forwarded headers only from your proxy?

## Summary and further reading

A reverse proxy is the request's second hop, and its log names the reason for every 502. Preserve client context, retry deliberately, and avoid sticky state.

- `man 8 nginx`, nginx `ngx_http_proxy_module` documentation: <https://nginx.org/en/docs/http/ngx_http_proxy_module.html>
- `man 1 haproxy`

## Navigation

Previous: [TLS certificates](04-tls-certificates.md)
Next: [A DNS server with BIND](06-dns-server-bind.md)
Module: [Module 12 overview](README.md)
