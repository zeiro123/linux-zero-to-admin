---
title: The SSH protocol
module: 10
lesson: 01
difficulty: beginner
time: 25 minutes
prerequisites: [09-18]
---

# The SSH protocol

| | |
|---|---|
| Difficulty | Beginner |
| Estimated time | 25 minutes |
| Prerequisites | Lesson 09.18 |

## What you will be able to do

- Name the three protocol layers inside SSH and what each establishes.
- Read a `-vv` connection log and identify key exchange, host key and authentication.
- Explain trust on first use and what the known_hosts entry actually asserts.
- Recognise the difference between a host key warning and an authentication failure.

## Why it matters

SSH is the door to every server you manage. Understanding the handshake turns two very different alarms into clear diagnoses: a changed host key is either a rebuilt server or an interception, and neither is answered by typing `yes`.

## In plain language

SSH does three things in order: agree on encryption, prove the server's identity, then prove yours. The first is key exchange, the second is the host key, the third is your key or password.

## Technically

| Layer | Purpose |
|---|---|
| Transport | Key exchange, cipher, MAC, server authentication |
| Authentication | Client proves identity (public key, password, certificate) |
| Connection | Channels: sessions, port forwards, agent forwarding |

Key exchange negotiates a shared secret. Modern OpenSSH prefers hybrid post-quantum key exchange (`mlkem768x25519-sha256`), then proves the server's identity with its host key. Only then does authentication start.

Host keys live in `/etc/ssh/ssh_host_*_key`. The client stores the server's public key in `~/.ssh/known_hosts` on first connection: that is trust on first use.

## Diagram

```mermaid
sequenceDiagram
    participant C as client
    participant S as server
    C->>S: version exchange
    C->>S: key exchange init
    S->>C: KEX + host key signature
    Note over C,S: encrypted channel established
    C->>S: publickey auth
    S->>C: success, channel opened
```

Encryption and server identity first, your identity second.

## Commands

### The connection, as the client saw it

```bash
ssh -vv -p 2222 root@127.0.0.1 true
```

```text
debug1: Remote protocol version 2.0, remote software version OpenSSH_10.2p1 Ubuntu-2ubuntu3.8
debug1: kex: algorithm: mlkem768x25519-sha256
debug1: kex: host key algorithm: ssh-ed25519
debug1: Server host key: ssh-ed25519 SHA256:Hh/n0XgKOUXMfAXQ6btOpFUDQHZ3VYlmEFdH8Mh/lpY
Authenticated to 127.0.0.1 ([127.0.0.1]:2222) using "publickey".
debug1: channel 0: new session [client-session] (inactive timeout: 0)
```

Line by line: the server's version is disclosed before encryption, which is why banners matter. The key exchange is a hybrid of a post-quantum algorithm and X25519; the host key algorithm is Ed25519 and its fingerprint is what `known_hosts` records. `using "publickey"` is the authentication method, and the channel line shows the connection layer starting.

### The fingerprint

```bash
ssh-keyscan -p 2222 -t ed25519 127.0.0.1
```

```text
# 127.0.0.1:2222 SSH-2.0-OpenSSH_10.2p1 Ubuntu-2ubuntu3.8
[127.0.0.1]:2222 ssh-ed25519 AAAAC3NzaC1lZDI1NTE5AAAAIPngv/IpOu48ES1Qg
```

Line by line: the server's public host key, in the form the client stores. Verifying this fingerprint out of band, by another channel, is what turns trust-on-first-use into actual trust.

## Files and configuration

| Path | Purpose |
|---|---|
| `~/.ssh/known_hosts` | Server host keys seen so far |
| `/etc/ssh/ssh_host_*_key` | Server private host keys |
| `/etc/ssh/sshd_config` | Server configuration |
| `~/.ssh/config` | Client per-host configuration |
| `ssh -Q kex`, `ssh -Q key` | Supported algorithms |

## Guided walkthrough

1. Connect verbosely and read the three phases.

   ```bash
   ssh -vv -o StrictHostKeyChecking=accept-new HOST true 2>&1 | grep -E 'kex:|host key|Authenticated' | head -5
   ```

2. Read the stored host key.

   ```bash
   ssh-keygen -F HOST | head -3
   ```

3. List the algorithm classes your client supports.

   ```bash
   ssh -Q kex | head -5; ssh -Q key | head -6
   ```

4. Remove one host's entry and reconnect to see the prompt again.

   ```bash
   ssh-keygen -R HOST; ssh HOST true
   ```

## Common mistakes

### Typing `yes` at a host key warning

Cause: it removes the obstacle.

Fix: a changed key means the server was rebuilt or something is intercepting. Verify the fingerprint before answering.

### Deleting `known_hosts` to silence warnings

Cause: it works.

Fix: it disables the only detection you have. Remove the single entry with `ssh-keygen -R`.

### Confusing host key and user key

Cause: both are SSH keys.

Fix: the host key proves the server; your key authenticates you. `known_hosts` versus `authorized_keys`.

### Assuming encryption starts immediately

Cause: the connection is "secure".

Fix: the version string is sent in clear, which is why minimal banners are recommended.

## Security notes

- Host key verification is the defence against interception; `StrictHostKeyChecking no` disables it and belongs only in tests.
- Prefer Ed25519 host and user keys; they are small, fast and not affected by RSA parameter choices.
- Certificates (host or user) replace trust-on-first-use at scale, signed by a CA you control.
- Ciphers and key exchange lists can be restricted; `ssh -Q` shows what is available.

## Who uses this

- System administrators: daily connections and first-contact verification.
- DevOps engineers: automation that must not prompt.
- Network engineers: device access over SSH.
- Security practitioners: interception detection.
- Support staff: telling "host key changed" from "password wrong".

## Debian and RHEL differences

| Item | Debian family | RHEL family |
|---|---|---|
| Server package | `openssh-server` | `openssh-server` |
| Host key generation | at install | at install, with `sshd-keygen` |
| Default config dir | `/etc/ssh/sshd_config.d/` | `/etc/ssh/sshd_config.d/` |

## Exercises

**Beginner.** Name the three SSH protocol layers and what each provides.

**Intermediate.** Use `-vv` to identify the key exchange and host key algorithms for one connection.

**Challenge.** A host key warning appears on a server nobody rebuilt. Write the checks you would run before typing `yes`, and the outcome that would make you refuse.

## Knowledge check

1. What does key exchange establish?
2. What does the host key prove?
3. Where are host keys stored on the client?
4. What is trust on first use?
5. Why is a changed host key not just an inconvenience?

## Summary and further reading

SSH negotiates encryption, proves the server, then authenticates you. The host key is the server's identity, and `known_hosts` is your record of it.

- `man 1 ssh`, `man 5 sshd_config`, `man 1 ssh-keygen`
- `man 1 ssh-keyscan`

## Navigation

Previous: [Module 09 overview](../09-networking/README.md)
Next: [SSH keys and key management](02-keys-and-key-management.md)
Module: [Module 10 overview](README.md)
