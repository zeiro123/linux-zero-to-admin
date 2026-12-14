# Module 10 solutions

Worked answers, in the order of `exercises.md`.

## Beginner

**1.** Transport (key exchange and encryption), authentication (who you are), connection (channels).

**2.** The public key goes into `authorized_keys`; the private key never leaves the client.

**3.** `ssh-keygen -l -f ~/.ssh/id_ed25519.pub`.

**4.** The server's public host keys, recorded on first connection.

**5.** `scp -P 2222 file user@host:/path/`.

## Intermediate

**6.** A `Host db` block with `HostName`, `Port 2222`, `User ops`, `IdentityFile`, and `ServerAliveInterval 30`.

**7.** `ssh -o PreferredAuthentications=password -o PubkeyAuthentication=no host` fails once `PasswordAuthentication no` is effective.

**8.** Compare `Total bytes sent` from two `rsync -a --stats` runs.

**9.** `ssh -f -N -L 8081:127.0.0.1:9000 host`, then `curl -w '%{http_code}' http://127.0.0.1:8081/` returns 200.

**10.** `sshd -T | grep -E 'passwordauthentication|permitrootlogin|maxauthtries'`.

## Challenge

**11.** `PasswordAuthentication no`, `PermitRootLogin no`, `AllowGroups admins`, `Match Address 10.0.0.0/24` if the bastion range is known; prove with `sshd -t` and `sshd -T`.

**12.** Seven `--link-dest` runs against the previous day's tree; unchanged files share inodes, so each snapshot costs only the changed files plus metadata. A file that changes daily is stored in full in each snapshot.

**13.** `-R` with `GatewayPorts yes` exposes the database to anyone who can reach the server, and the vendor's traffic traverses your hosts. Prefer a dedicated VPN or a bastion with per-command authorisation and logging.

**14.** `tmux new-session -d -s migrate 'command'`, then `tmux capture-pane -t migrate -p | tail` and `tmux has-session -t migrate`.

## Quiz answers

1. Transport, authentication and connection.
2. A hybrid post-quantum and X25519 key exchange, then a host key signature.
3. Ed25519 by default.
4. It proves the server's identity.
5. It records the server's public host key.
6. A changed key may indicate interception.
7. Ed25519.
8. Permission denied (publickey) if permissions are too open.
9. A passphrase protects a stolen key.
10. `ssh-agent` holds decrypted keys for a session.
11. `Host` is an alias; `HostName` is the address.
12. The first value set wins.
13. It reaches a host through a bastion without agent forwarding.
14. Probe interval and number of missed probes before disconnect.
15. It disables the interception check.
16. `PasswordAuthentication no`.
17. It validates the configuration without applying it.
18. It prints the effective configuration after includes.
19. Accounts not matching it are refused.
20. Local and dynamic forwards listen on the client; a remote forward listens on the server.
