---
title: The SSH client configuration
module: 10
lesson: 03
difficulty: intermediate
time: 25 minutes
prerequisites: [10-02]
---

# The SSH client configuration

| | |
|---|---|
| Difficulty | Intermediate |
| Estimated time | 25 minutes |
| Prerequisites | Lesson 10.02 |

## What you will be able to do

- Write host blocks that remove repetitive flags from every command.
- Use `ProxyJump` to reach hosts behind a bastion.
- Set keepalives so idle sessions survive.
- Split configuration across files with `Include`.

## Why it matters

Once you manage more than two servers, the long `ssh -i ... -p ... -o ...` command becomes a liability: people paste the wrong flags, or write them into scripts where they rot. `~/.ssh/config` is the fix, and it applies to `scp`, `rsync`, `git` and everything else that shells out to ssh.

## In plain language

A host block is a set of defaults: for this alias, use this name, port, user and key. After that, `ssh lab` means all of it.

## Technically

Blocks are matched top to bottom; the first value set for a keyword wins. `Host` patterns can include wildcards. Keywords worth knowing: `HostName`, `User`, `Port`, `IdentityFile`, `IdentitiesOnly`, `ProxyJump`, `ServerAliveInterval`, `ServerAliveCountMax`, `ForwardAgent`, `LocalForward`, `RemoteForward`, `Include`.

`Match` allows conditional blocks on user, host, original host or exec.

## Diagram

```mermaid
flowchart LR
    A["ssh lab"] --> B[Host lab block]
    B --> C[HostName 127.0.0.1]
    B --> D[Port 2222]
    B --> E[IdentityFile ...]
    C --> F[connection]
    D --> F
    E --> F
```

The alias expands to a full connection specification.

## Commands

### A working block

```bash
cat > /root/.ssh/config <<'EOF'
Host lab
    HostName 127.0.0.1
    Port 2222
    User root
    IdentityFile /root/.ssh/id_ed25519
    StrictHostKeyChecking no
    UserKnownHostsFile /dev/null
EOF
chmod 600 /root/.ssh/config
ssh lab 'echo via-config-host-block'
```

```text
via-config-host-block
```

Line by line: the alias `lab` carries the port, user and key, so the command needs no flags. The `StrictHostKeyChecking no` and `/dev/null` known hosts are conveniences for this lab only; never use them for real hosts, because they disable the interception check from lesson 10.01.

### A bastion configuration

```text
Host bastion
    HostName bastion.example.com
    User ops
    IdentityFile ~/.ssh/id_ops

Host internal-*
    User ops
    ProxyJump bastion
    ServerAliveInterval 30
    ServerAliveCountMax 3
```

Line by line: anything matching `internal-*` is reached through `bastion`, without agent forwarding and without a second manual hop. Keepalives send a probe every 30 seconds and give up after three misses, which closes dead sessions instead of leaving them hanging.

## Files and configuration

| Path | Purpose |
|---|---|
| `~/.ssh/config` | Per-user client configuration, 600 |
| `/etc/ssh/ssh_config` | System-wide defaults |
| `/etc/ssh/ssh_config.d/` | Drop-in configuration |
| `ssh -G HOST` | Print the effective configuration |

## Guided walkthrough

1. Inspect effective settings for a host.

   ```bash
   ssh -G lab | grep -E '^(hostname|port|user|identityfile)' | head -5
   ```

2. Add a wildcard block for a domain.

   ```text
   Host *.lab.example
       User labuser
       IdentityFile ~/.ssh/lab_ed25519
       ServerAliveInterval 20
   ```

3. Use `Match` to vary by user.

   ```text
   Match host *.example user root
       IdentityFile ~/.ssh/root_ed25519
   ```

4. Test a ProxyJump by name rather than by flags.

   ```bash
   ssh -J bastion internal-db 'hostname'
   ```

## Common mistakes

### `Host` used as a hostname

Cause: it looks like the address.

Fix: `Host` is the alias; `HostName` is where it connects. Both are needed when they differ.

### Later blocks not taking effect

Cause: it seems that the last value should win.

Fix: the first value wins. Put specific blocks before wildcards.

### Config with open permissions ignored

Cause: ssh does not warn clearly.

Fix: `chmod 600 ~/.ssh/config`.

### Agent forwarding on a bastion

Cause: it makes nested ssh work.

Fix: anyone who becomes root on the bastion can use your agent. Use `ProxyJump`.

## Security notes

- `~/.ssh/config` can carry `ProxyCommand` and `Match exec`, both of which run local commands on connection; review other people's configs like scripts.
- `ForwardAgent no` on shared hosts is a hardening default.
- `StrictHostKeyChecking no` in a config file applies to every host it matches, silently.
- Keepalives help survive NAT timeouts and also keep idle privileged sessions alive longer than you may want.

## Who uses this

- System administrators: many hosts, consistent flags.
- DevOps engineers: git over SSH and deployment targets.
- Network engineers: jump hosts as standard.
- Security practitioners: reviewing where credentials are usable.
- Support staff: shorter, less error-prone commands.

## Debian and RHEL differences

| Item | Debian family | RHEL family |
|---|---|---|
| System config | `/etc/ssh/ssh_config` | `/etc/ssh/ssh_config` |
| Drop-in dir | `/etc/ssh/ssh_config.d/` | `/etc/ssh/ssh_config.d/` |
| `Include` support | OpenSSH 7.3+ | OpenSSH 7.3+ |

## Exercises

**Beginner.** Create an alias with a non-default port and user, and connect with one word.

**Intermediate.** Use `ssh -G` to prove which identity file would be offered for a host.

**Challenge.** Write a configuration for ten internal hosts behind two bastions, with keepalives, per-environment keys and no agent forwarding, and explain the match order.

## Knowledge check

1. What is the difference between `Host` and `HostName`?
2. Which value wins when a keyword appears twice?
3. What does `ProxyJump` do?
4. What do the two keepalive keywords do?
5. Why is agent forwarding risky?

## Summary and further reading

`~/.ssh/config` turns flags into named hosts and applies to every tool that uses ssh. Specific blocks first, aliases not addresses, and ProxyJump rather than agent forwarding.

- `man 5 ssh_config`, `man 1 ssh`
- `man 5 ssh_config` section on `Match`

## Navigation

Previous: [SSH keys and key management](02-keys-and-key-management.md)
Next: [Hardening sshd](04-sshd-hardening.md)
Module: [Module 10 overview](README.md)
