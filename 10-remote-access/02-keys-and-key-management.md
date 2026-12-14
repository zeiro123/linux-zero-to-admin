---
title: SSH keys and key management
module: 10
lesson: 02
difficulty: intermediate
time: 30 minutes
prerequisites: [10-01]
---

# SSH keys and key management

| | |
|---|---|
| Difficulty | Intermediate |
| Estimated time | 30 minutes |
| Prerequisites | Lesson 10.01 |

## What you will be able to do

- Generate an Ed25519 key with a passphrase and explain the trade-off.
- Install a public key correctly, with the permissions that matter.
- Use `ssh-agent` so a passphrase is asked once per session.
- Rotate and revoke keys deliberately.

## Why it matters

Key-based login is the single most valuable change you can make to a server: it removes password guessing from the threat model. Done carelessly it also creates a permanent credential that nobody rotates and nobody can attribute.

## In plain language

You keep a private key; the server keeps your public key in a list. The server sends a challenge, you sign it, and it checks the signature.

The private key never travels.

## Technically

| Type | Notes |
|---|---|
| Ed25519 | Default choice: 256-bit, small, fast |
| ECDSA | Fine, but no advantage over Ed25519 |
| RSA | Only if old clients require it; use 3072 bits or more |

`ssh-keygen -t ed25519 -a 100 -C comment` creates a key with a passphrase. `authorized_keys` holds one public key per line, with optional options first: `from=`, `command=`, `no-port-forwarding`, `restrict`.

Permissions: `~/.ssh` 700, `authorized_keys` 600, private key 600. `sshd` refuses keys with looser permissions of the client's home or file.

## Diagram

```mermaid
flowchart LR
    K[private key stays here] --> S[sign challenge]
    S --> V{server verifies with public key}
    V -->|match| A[login allowed]
```

Possession of the private key is the credential.

## Commands

### Creating and reading a key

```bash
ssh-keygen -q -t ed25519 -N '' -f /root/.ssh/id_ed25519
ssh-keygen -l -f /root/.ssh/id_ed25519.pub
```

```text
256 SHA256:62u2SQNBDw6WsiqT5KjyiQIsA5tO/CRiFG1+xtcRaC0 root@329618ef54ff (ED25519)
```

Line by line: `-N ''` creates a key with no passphrase, acceptable for automated accounts and wrong for a human. `-l -f` prints the fingerprint, bit size, comment and type: this is the string you compare with the server's record.

### The public key itself

```text
ssh-ed25519 AAAAC3NzaC1lZDI1NTE5AAAAIJ3xEzGDnYW1JHatz5+owTTN root@host
```

Line by line: type, base64 key material, comment. The comment is not security-relevant but is what makes an audit readable.

### Installing it

```bash
ssh-copy-id -i ~/.ssh/id_ed25519.pub user@host
```

Line by line: it appends to `authorized_keys` with correct permissions and does not overwrite existing keys, which is what hand-copying gets wrong.

## Files and configuration

| Path | Purpose |
|---|---|
| `~/.ssh/id_*` | Private keys, 600 |
| `~/.ssh/id_*.pub` | Public keys |
| `~/.ssh/authorized_keys` | Keys allowed to log in as this user, 600 |
| `~/.ssh/known_hosts` | Server host keys |
| `/etc/ssh/sshd_config` | `AuthorizedKeysFile`, `PubkeyAuthentication` |

## Guided walkthrough

1. Create a key with a passphrase and check permissions.

   ```bash
   ssh-keygen -t ed25519 -a 100 -C "lab@$(hostname)" -f ~/.ssh/lab_ed25519
   ls -l ~/.ssh/lab_ed25519*
   ```

2. Install it and test.

   ```bash
   ssh-copy-id -i ~/.ssh/lab_ed25519.pub user@HOST
   ssh -i ~/.ssh/lab_ed25519 user@HOST 'id -un'
   ```

3. Load it into the agent once.

   ```bash
   eval "$(ssh-agent -s)"; ssh-add ~/.ssh/lab_ed25519; ssh-add -l
   ```

4. Add a restrictive option to one key.

   ```bash
   printf 'restrict,command="/usr/bin/id" %s\n' "$(cat ~/.ssh/lab_ed25519.pub)" >> ~/.ssh/authorized_keys
   ```

## Common mistakes

### `Permission denied (publickey)` with the right key

Cause: permissions on the home directory or `authorized_keys` are too open, so `sshd` ignores the file.

Fix: `chmod 700 ~/.ssh`, `chmod 600 ~/.ssh/authorized_keys`, `chmod go-w ~`.

### Copying the private key to a server

Cause: it makes the connection work.

Fix: never. Copy the public key; if you did, rotate.

### One key for everything

Cause: convenience.

Fix: per-purpose keys, so one revocation does not break everything and an audit can attribute use.

### Keys that never expire

Cause: they keep working.

Fix: rotate on a schedule and on staff changes; `authorized_keys` is a list of permanent credentials.

## Security notes

- A passphrase protects a stolen private key; the agent makes it usable.
- `authorized_keys` options (`from=`, `command=`, `restrict`) bound what a key can do, which matters for automation.
- `ssh-agent` forwarding (`-A`) exposes your agent to the remote host; use `-J` (ProxyJump) instead.
- Certificate-based auth with short lifetimes removes most key-management pain at scale.

## Who uses this

- System administrators: access control.
- DevOps engineers: deployment keys with restricted commands.
- Network engineers: device keys.
- Security practitioners: credential hygiene and attribution.
- Support staff: the first fix for a password-prompting server.

## Debian and RHEL differences

| Item | Debian family | RHEL family |
|---|---|---|
| `ssh-copy-id` | `openssh-client` | `openssh-clients` |
| Agent service | `ssh-agent` | `ssh-agent` |
| `authorized_keys` location | `~/.ssh/` | `~/.ssh/` |

## Exercises

**Beginner.** Generate a key, report its fingerprint, and install it on a lab VM.

**Intermediate.** Show that an over-permissive `authorized_keys` is ignored, and fix it.

**Challenge.** Design key management for twenty administrators and fifty servers: key types, lifetimes, revocation, and how you would attribute a login to a person.

## Knowledge check

1. Which key leaves your machine?
2. What does the fingerprint identify?
3. What permissions must `authorized_keys` have?
4. What does `ssh-agent` do?
5. Why is one shared key a bad practice?

## Summary and further reading

A key pair is a credential: the private half never moves, the public half goes into `authorized_keys`. Use Ed25519, protect with a passphrase, restrict where you can, and rotate.

- `man 1 ssh-keygen`, `man 5 authorized_keys`, `man 1 ssh-agent`
- `man 1 ssh-copy-id`

## Navigation

Previous: [The SSH protocol](01-ssh-protocol-and-handshake.md)
Next: [The SSH client configuration](03-ssh-config.md)
Module: [Module 10 overview](README.md)
