# Module 12 solutions

Worked answers, in the order of `exercises.md`.

## Beginner

**1.** Install, configure, validate, start, enable, document.

**2.** `nginx -T` prints each configuration file with its path before the block it contributed.

**3.** `curl -sI` on both paths and compare the header set; `always` keeps it on errors.

**4.** `echo | openssl s_client -connect host:443 -servername host 2>/dev/null | openssl x509 -noout -subject -issuer` plus the protocol line from `s_client`.

**5.** `CREATE ROLE app LOGIN PASSWORD '...'; CREATE DATABASE appdb OWNER app;`.

## Intermediate

**6.** Enable with `a2ensite`, add a `<Directory>` block with `Require all granted`, `configtest`, reload.

**7.** Stop the upstream, request the proxied URL, then `tail /var/log/nginx/error.log` for `connect() failed (111: Connection refused)`.

**8.** Zone file plus `named-checkzone`, `allow-transfer { none; }`, then `dig AXFR` returns `; Transfer failed.`

**9.** `dhcpd -t -cf /etc/dhcp/dhcpd.conf`, which prints the lease and PID paths on success.

**10.** `SHOW GRANTS FOR 'app'@'localhost'`; then attempt a `CREATE TABLE` and read the denial.

## Challenge

**11.** `upstream` block with two servers, `proxy_next_upstream error timeout`, `max_fails` and `fail_timeout`; kill one and show 200s continue.

**12.** Three `server` blocks on one certificate with SANs, certbot with `--deploy-hook 'systemctl reload nginx'`, and a `s_client` check per name.

**13.** Relay-only: SPF includes the provider, DKIM signed by them, DMARC `p=none` first with reporting; self-hosting needs PTR, reputation and 24x7 queue handling.

**14.** Symptom, then state, socket, reachability, config validity, logs, reproduction, cause, fix, prevention.

## Quiz answers

1. `is-active` reports running state; `is-enabled` reports boot behaviour.
2. `nginx -t` validates syntax; `nginx -T` prints the merged configuration.
3. A symlink into `sites-enabled`.
4. So the header is also sent on error responses.
5. `a2ensite` enables a virtual host; `a2enmod` enables a module.
6. A `<Directory>` block with `Require all granted`.
7. The request had no matching virtual host or the directory was denied.
8. It performs a TLS handshake and prints the certificate chain.
9. A CA-signed certificate for a name, with the intermediate chain.
10. Because the running server keeps the old certificate in memory.
11. 502 means the proxy could not get a valid response from the upstream.
12. `X-Forwarded-For` (and `X-Real-IP`).
13. `proxy_set_header X-Forwarded-Proto`.
14. `named-checkzone`.
15. The serial tells secondaries whether to transfer.
16. `allow-transfer { none; }`.
17. `dhcpd -t`.
18. `authoritative` makes the server NAK wrong addresses.
19. `peer` matches the OS user over a local socket.
20. `bind-address = 127.0.0.1` means it listens on loopback only.
