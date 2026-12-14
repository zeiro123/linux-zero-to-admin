---
title: Tunnels and port forwarding
module: 10
lesson: 07
difficulty: advanced
time: 35 minutes
prerequisites: [10-06]
---

# Tunnels and port forwarding

| | |
|---|---|
| Difficulty | Advanced |
| Estimated time | 35 minutes |
| Prerequisites | Lesson 10.06 |

## What you will be able to do

- Use local, remote and dynamic forwarding for the right purpose.
- Reach a service that only listens on a private address.
- Explain the security consequence of each forwarding mode.
- Prefer `ProxyJump` over a forwarding chain where it applies.

## Why it matters

Tunnels turn "this service is unreachable from here" into a working connection without changing a firewall, and they are also how people accidentally expose internal services to the internet.

The three modes differ only in who initiates and where the listening socket appears, which is exactly what people confuse.

## In plain language

**Local** (`-L`): open a port on my machine, forward it to something the server can reach.

**Remote** (`-R`): open a port on the server, forward it back to something my machine can reach.

**Dynamic** (`-D`): open a SOCKS proxy on my machine and send each connection wherever the server can reach it.

## Technically

`-L localport:host:hostport` binds on the client. `-R remoteport:host:hostport` binds on the server, which requires `GatewayPorts` and firewall consideration to be useful beyond localhost. `-D port` runs a SOCKS5 proxy whose destinations are resolved and connected from the server side.

`-N` means no command, `-f` backgrounds after authentication, `-T` disables TTY allocation. `ExitOnForwardFailure yes` makes a failed forward fatal instead of silent.

## Diagram

```mermaid
flowchart LR
    subgraph client
        P1[8081]
        P2[SOCKS 1080]
    end
    subgraph server
        S1[127.0.0.1:9000]
    end
    P1 -->|"ssh -L"| S1
    P2 -->|"ssh -D"| S1
```

Local and dynamic both listen on the client.

## Commands

### Local forwarding, proven

```bash
ssh -f -N -L 8081:127.0.0.1:9000 -p 2222 root@127.0.0.1
curl -sS -o /dev/null -w 'local-forward code=%{http_code}\n' http://127.0.0.1:8081/
```

```text
local-forward code=200
```

Line by line: a service bound to `127.0.0.1:9000` on the server became reachable at `127.0.0.1:8081` on the client. `-f -N` runs it in the background with no command, which is what you want for a tunnel. The 200 proves the whole path.

### Dynamic forwarding

```bash
ssh -f -N -D 1080 -p 2222 root@127.0.0.1
curl -sS -o /dev/null -w 'socks code=%{http_code}\n' --socks5 127.0.0.1:1080 http://127.0.0.1:9000/
```

```text
socks code=200
```

Line by line: `-D 1080` exposes a SOCKS5 proxy; the request is resolved and connected by the server. This is how a browser is pointed at an internal network without per-service tunnels.

### Remote forwarding

```bash
ssh -f -N -R 9090:127.0.0.1:9000 -p 2222 root@127.0.0.1
```

Line by line: this would open port 9090 on the server and forward connections back to the client's port 9000. It binds to loopback by default; exposing it further needs `GatewayPorts yes` on the server, which is a deliberate decision, not a default.

## Files and configuration

| Item | Purpose |
|---|---|
| `-L`, `-R`, `-D` | Local, remote, dynamic |
| `ExitOnForwardFailure yes` | Fail loudly if the forward cannot bind |
| `GatewayPorts` (server) | Allow remote forwards beyond loopback |
| `AllowTcpForwarding` (server) | Permit or forbid forwarding |
| `LocalForward` / `RemoteForward` in config | Persistent equivalents |

## Guided walkthrough

1. Find a service bound to loopback only.

   ```bash
   ss -tlnp | grep 127.0.0.1
   ```

2. Tunnel it and prove the difference.

   ```bash
   curl -sS -o /dev/null -w '%{http_code}\n' http://SERVER:9000/ || echo "unreachable directly"
   ssh -f -N -L 8081:127.0.0.1:9000 SERVER
   curl -sS -o /dev/null -w '%{http_code}\n' http://127.0.0.1:8081/
   ```

3. Add the forward to your config so it survives without flags.

   ```text
   Host db-tunnel
       HostName SERVER
       LocalForward 5433 127.0.0.1:5432
       ExitOnForwardFailure yes
   ```

4. Close it deliberately and confirm the port is gone.

   ```bash
   pkill -f 'ssh -f -N -L 8081'; ss -tln | grep 8081 || echo "closed"
   ```

## Common mistakes

### Tunnel that silently fails to bind

Cause: the local port is already in use.

Fix: add `ExitOnForwardFailure yes`, and check with `ss -tln`.

### Expecting `-R` to be reachable from the internet

Cause: it "opens a port on the server".

Fix: it binds loopback unless `GatewayPorts` allows more.

### Leaving a tunnel running for weeks

Cause: it keeps working.

Fix: tunnels are unauthenticated listeners; close them, and prefer a proper VPN for standing access.

### Confusing which side listens

Cause: the flags look symmetrical.

Fix: local and dynamic listen on the client; remote listens on the server.

## Security notes

- A `-R` forward with `GatewayPorts yes` exposes an internal service to anyone who can reach the server; that is how accidental data leaks happen.
- SOCKS proxies created with `-D` bypass per-service firewall rules, because the destination is chosen after the connection is established.
- `AllowTcpForwarding no` on a bastion is a real control; without it, any user can tunnel anything they can reach.
- A tunnel carries whatever protocol you send, so it is not a substitute for encrypting the application.

## Who uses this

- System administrators: reaching admin interfaces bound to loopback.
- DevOps engineers: database access without exposing ports.
- Network engineers: management plane access.
- Security practitioners: exfiltration path analysis.
- Support staff: "the tool needs a local port" in a locked-down network.

## Debian and RHEL differences

| Item | Debian family | RHEL family |
|---|---|---|
| `AllowTcpForwarding` | supported | supported |
| Default `GatewayPorts` | `no` | `no` |
| SELinux on added listeners | n/a | may require port labelling |

## Exercises

**Beginner.** Reach a loopback-only HTTP service through `-L` and prove it with curl.

**Intermediate.** Explain the difference in listening side between `-L` and `-R`, using `ss` output from both ends.

**Challenge.** A vendor needs access to a database in a private subnet. Compare an `-L` tunnel, a `-R` tunnel and a VPN, and state which you would approve and why.

## Knowledge check

1. Which side listens with `-L`?
2. Which side listens with `-R`?
3. What does `-D` provide?
4. What server setting limits remote forwards?
5. Why are long-lived tunnels a risk?

## Summary and further reading

Local forwards reach out from the client, remote forwards reach back to it, dynamic makes the server a proxy. Know which side listens, and treat a forward as an exposure wherever it binds.

- `man 1 ssh` sections on forwarding
- `man 5 sshd_config` for `AllowTcpForwarding` and `GatewayPorts`

## Navigation

Previous: [rsync](06-rsync.md)
Next: [tmux](08-tmux.md)
Module: [Module 10 overview](README.md)
