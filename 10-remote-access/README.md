# Module 10: Remote access

Manage machines you cannot see: authenticate without passwords, configure the client and server, move data efficiently, reach private services, and keep sessions alive.

## Objectives

By the end of this module you can:

- Explain the SSH handshake and verify a server's identity.
- Run key-based authentication and harden `sshd` without locking yourself out.
- Copy and synchronise data with `scp`, `sftp` and `rsync`.
- Open and reason about local, remote and dynamic tunnels.
- Keep work alive across disconnects with tmux.

## Prerequisites

- Module 09

## Time

About 11 hours for lessons and labs at an average pace.

## Lessons

| # | Lesson | Topics |
|---|---|---|
| 01 | [The SSH protocol](01-ssh-protocol-and-handshake.md) | layers, key exchange, host keys, trust on first use |
| 02 | [SSH keys and key management](02-keys-and-key-management.md) | Ed25519, `authorized_keys`, agent, rotation |
| 03 | [The SSH client configuration](03-ssh-config.md) | host blocks, ProxyJump, keepalives |
| 04 | [Hardening sshd](04-sshd-hardening.md) | passwords off, root login, validation |
| 05 | [scp and sftp](05-scp-and-sftp.md) | copying, batch mode, limits |
| 06 | [rsync](06-rsync.md) | deltas, `--delete`, excludes, snapshots |
| 07 | [Tunnels and port forwarding](07-tunnels-and-port-forwarding.md) | `-L`, `-R`, `-D`, exposure |
| 08 | [tmux](08-tmux.md) | sessions, panes, capture, survival |

## Labs

| Lab | What it builds |
|---|---|
| [Lab 01: Key-based login](labs/lab-01-key-based-login.md) | keys in place, passwords disabled safely |
| [Lab 02: rsync backup](labs/lab-02-rsync-backup.md) | incremental sync and hard-link snapshots |
| [Lab 03: Tunnel a service](labs/lab-03-tunnel-a-service.md) | local and SOCKS forwards proven |

## Assessment

- [Exercises](exercises.md): fourteen tasks, three tiers
- [Solutions](solutions.md): worked answers, including the quiz
- [Quiz](quiz.md): twenty questions
- [Cheat sheet](cheatsheet.md): one page of commands

## What comes next

[Module 11: Shell scripting](../11-shell-scripting/README.md). Feeds projects 04 and 10.

Back to the [repository overview](../README.md) or the [curriculum](../CURRICULUM.md).
