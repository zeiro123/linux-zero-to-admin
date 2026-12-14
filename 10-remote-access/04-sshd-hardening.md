---
title: Hardening sshd
module: 10
lesson: 04
difficulty: intermediate
time: 30 minutes
prerequisites: [10-03]
---

# Hardening sshd

| | |
|---|---|
| Difficulty | Intermediate |
| Estimated time | 30 minutes |
| Prerequisites | Lesson 10.03 |

## What you will be able to do

- Change the settings that actually reduce risk, in priority order.
- Validate a configuration change before restarting the service.
- Explain what each hardening option does and what it breaks.
- Recognise that changing the port is not a security control.

## Why it matters

SSH is exposed to the internet on most servers and is therefore scanned continuously. Password authentication is the single largest removable risk; everything else is a smaller reduction of the same exposure.

A bad `sshd_config` change locks you out of a remote machine, so the discipline is: validate, then reload, never restart blind.

## In plain language

Turn off passwords, turn off direct root login, decide who may connect and from where, then add rate limiting. Validate the file, reload the daemon, and keep an existing session open until the new one works.

## Technically

| Setting | Recommended |
|---|---|
| `PasswordAuthentication` | `no` once keys work |
| `PermitRootLogin` | `no`, or `prohibit-password` |
| `PubkeyAuthentication` | `yes` |
| `AllowUsers` / `AllowGroups` | restrict to real accounts |
| `MaxAuthTries` | `3` |
| `ClientAliveInterval` | `300` |
| `X11Forwarding` | `no` on servers |
| `UsePAM` | `yes` where PAM accounts are used |

`sshd -t` validates the configuration without applying it; `sshd -T` prints the effective configuration after all includes and defaults.

## Diagram

```mermaid
flowchart LR
    C[connection] --> A{AllowUsers match?}
    A -->|no| R[reject]
    A -->|yes| B{Pubkey ok?}
    B -->|no, passwords off| R
    B -->|yes| S[session]
```

Access is decided in layers: who, then how.

## Commands

### What the daemon actually believes

```bash
sshd -T | grep -E '^(permitrootlogin|passwordauthentication|pubkeyauthentication|port)'
```

```text
passwordauthentication no
permitrootlogin prohibit-password
port 2222
pubkeyauthentication yes
```

Line by line: `sshd -T` resolves includes, drop-ins and defaults, so this is the effective configuration rather than the file you think you edited. It is the only trustworthy view before a reload.

### Validating before applying

```bash
sshd -t && echo "config valid"
```

Line by line: `-t` parses the configuration, including host keys and paths, and exits non-zero on error. Running it costs nothing and prevents the classic lockout: a syntax error that stops sshd from starting at all.

## Files and configuration

| Path | Purpose |
|---|---|
| `/etc/ssh/sshd_config` | Main server configuration |
| `/etc/ssh/sshd_config.d/*.conf` | Drop-ins, included first on Ubuntu |
| `/etc/ssh/ssh_host_*` | Host keys |
| `sshd -T` | Effective configuration |
| `journalctl -u ssh` | Daemon logs |

## Guided walkthrough

1. Read the effective configuration.

   ```bash
   sudo sshd -T | grep -E 'passwordauth|permitroot|maxauthtries|allowusers|clientalive' | sort
   ```

2. Write a drop-in rather than editing the main file.

   ```bash
   sudo tee /etc/ssh/sshd_config.d/10-hardening.conf >/dev/null <<'EOF'
   PasswordAuthentication no
   PermitRootLogin prohibit-password
   MaxAuthTries 3
   X11Forwarding no
   EOF
   sudo sshd -t && echo valid
   ```

3. Reload, keeping your current session open.

   ```bash
   sudo systemctl reload ssh
   ```

4. Confirm from a second terminal before closing the first, and confirm from the log.

   ```bash
   journalctl -u ssh -n 5 --no-pager
   ```

## Common mistakes

### Restarting sshd over SSH without validating

Cause: it usually works.

Fix: `sshd -t`, then `reload`. Keep the session open; a reload does not drop established connections.

### Locking out a user with `AllowUsers`

Cause: it looked like a list of permitted accounts.

Fix: it is a whitelist; anything not matching is refused, including your own account if you forget it.

### Believing a non-standard port is security

Cause: scanners default to 22.

Fix: it reduces log noise and nothing else. Keys and rate limiting are the controls; port changes are cosmetic.

### Disabling PAM on a system that needs it

Cause: `UsePAM no` looks minimal.

Fix: accounts, session limits and password expiry come from PAM. Leave it on unless you know why.

## Security notes

- Password authentication is the risk worth removing; every credential-stuffing attempt depends on it.
- `fail2ban` or `sshd`'s own limits reduce brute-force volume but do not replace keys.
- Restrict source addresses with firewall rules where the client addresses are known.
- 2FA (TOTP via PAM) is a strong addition when password login must stay for some accounts.

## Who uses this

- System administrators: every exposed server.
- DevOps engineers: hardened base images.
- Network engineers: device management access.
- Security practitioners: the most common audit finding after patching.
- Support staff: diagnosing "connection refused" after a hardening change.

## Debian and RHEL differences

| Item | Debian family | RHEL family |
|---|---|---|
| Service name | `ssh` | `sshd` |
| Drop-in include | top of main file | top of main file |
| SELinux port labels | n/a | `semanage port -a` needed for a new port |

## Exercises

**Beginner.** Print the effective values of four hardening settings.

**Intermediate.** Disable password authentication via a drop-in, validate, reload, and prove passwords are refused while keys still work.

**Challenge.** Write a hardening baseline for an internet-facing server with three named administrators, and state the one change that would lock you out if applied carelessly.

## Knowledge check

1. Which setting removes the largest risk?
2. What does `sshd -t` do?
3. What does `sshd -T` show that the file does not?
4. What does `AllowUsers` do to unmatched accounts?
5. Why is a non-standard port not a control?

## Summary and further reading

Hardening is a short list: no passwords, no direct root, restricted users, rate limits. Validate with `-t`, confirm with `-T`, reload rather than restart, and keep a session open.

- `man 5 sshd_config`, `man 8 sshd`
- `man 8 fail2ban` where installed

## Navigation

Previous: [The SSH client configuration](03-ssh-config.md)
Next: [scp and sftp](05-scp-and-sftp.md)
Module: [Module 10 overview](README.md)
