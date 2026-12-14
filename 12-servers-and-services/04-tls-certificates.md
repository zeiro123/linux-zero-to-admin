---
title: TLS certificates
module: 12
lesson: 04
difficulty: intermediate
time: 30 minutes
prerequisites: [12-03]
---

# TLS certificates

| | |
|---|---|
| Difficulty | Intermediate |
| Estimated time | 30 minutes |
| Prerequisites | Lesson 12.03 |

## What you will be able to do

- Read a certificate's subject, issuer and protocol with `openssl s_client`.
- Create a CSR and explain what a CA adds.
- Automate renewal with ACME and prove it worked.

## Why it matters

An expired certificate takes a service down as completely as a dead server, and it is entirely predictable. The skill is not issuing one certificate; it is knowing how to test what is actually being served.

## In plain language

A certificate binds a name to a public key, signed by someone the client trusts. The client verifies the chain; if a link is missing or the name does not match, it warns.

## Technically

`openssl s_client -connect host:port -servername name` performs a handshake and prints the chain the server sends. `-servername` matters: without SNI you may see a different certificate than browsers do.

Renewal with ACME: the client proves control of the name (HTTP-01 or DNS-01), receives a short-lived certificate, and renews on a timer.

## Diagram

```mermaid
flowchart LR
    L[leaf certificate] --> I[intermediate]
    I --> R[root CA]
    R --> T[client trust store]
```

The server must send the intermediate; the client already has the root.

## Commands

### What the server actually sends

```bash
echo | openssl s_client -connect 127.0.0.1:8443 -servername lab.local 2>/dev/null | grep -E 'subject=|issuer=|Protocol|Cipher'
```

```text
subject=CN=lab.local
issuer=CN=lab.local
New, TLSv1.3, Cipher is TLS_AES_256_GCM_SHA384
Protocol: TLSv1.3
```

Line by line: subject and issuer are the same because this is a self-signed lab certificate; on a real site the issuer would be a CA. The negotiated protocol is TLS 1.3 and the cipher is an AEAD suite, which is what you want to see when you retire older TLS versions.

## Files and configuration

| Path | Purpose |
|---|---|
| `/etc/ssl/certs/` | Certificates |
| `/etc/ssl/private/` | Keys, mode 600 |
| `/etc/letsencrypt/live/<name>/` | ACME output |
| `/etc/letsencrypt/renewal/` | Renewal configuration |
| `certbot renew --dry-run` | Test renewal |

## Guided walkthrough

1. Create a key and a CSR.

   ```bash
   openssl req -new -newkey rsa:2048 -nodes -keyout /tmp/lab.key -out /tmp/lab.csr -subj '/CN=lab.local'
   openssl req -in /tmp/lab.csr -noout -subject
   ```

2. Self-sign for a lab and serve it, then inspect.

   ```bash
   openssl req -x509 -key /tmp/lab.key -in /tmp/lab.csr -days 30 -out /tmp/lab.crt
   echo | openssl s_client -connect 127.0.0.1:8443 -servername lab.local 2>/dev/null | grep -E 'subject=|Protocol'
   ```

3. Test chain completeness.

   ```bash
   openssl s_client -connect example.com:443 -servername example.com -showcerts </dev/null 2>/dev/null | grep -c 'BEGIN CERTIFICATE'
   ```

4. Check expiry of a live certificate.

   ```bash
   echo | openssl s_client -connect example.com:443 -servername example.com 2>/dev/null | openssl x509 -noout -enddate
   ```

## Common mistakes

### Missing intermediate certificate

Cause: only the leaf was installed.

Fix: serve the full chain; browsers hide it, command-line clients fail.

### Renewal works but nginx serves the old file

Cause: the certificate file was replaced and the server not reloaded.

Fix: `--deploy-hook 'systemctl reload nginx'`, and verify with `s_client` afterwards.

### Testing without SNI

Cause: `s_client -connect host:443` alone.

Fix: add `-servername`; otherwise you may inspect the default vhost.

### Name mismatch

Cause: the certificate is for `www.example.com` and clients use `example.com`.

Fix: include both names (SAN), and test each.

## Security notes

- Private keys must be mode 600 and readable only by the service user.
- TLS 1.0 and 1.1 should be disabled; TLS 1.2 is the floor, 1.3 preferred.
- HSTS prevents downgrade attacks but is hard to undo; enable deliberately.
- Certificate transparency logs make every public certificate visible; internal names should not be issued publicly.

## Who uses this

- System administrators: web and mail TLS.
- DevOps engineers: automated issuance in deployment.
- Network engineers: appliance management certificates.
- Security practitioners: protocol and cipher review.
- Support staff: "the site is not private" warnings.

## Debian and RHEL differences

| Item | Debian family | RHEL family |
|---|---|---|
| ACME client | `certbot` | `certbot`, `certmonger` |
| Trust store | `/etc/ssl/certs` | `/etc/pki/tls/certs` |
| Renewal timer | `certbot.timer` | `certbot-renew.timer` |

## Exercises

**Beginner.** Print the subject, issuer and protocol of a live site's certificate.

**Intermediate.** Create a self-signed certificate for a lab name and prove it is served.

**Challenge.** Write the checks that would catch an expiring certificate and a missing intermediate before users do.

## Knowledge check

1. What does `-servername` do in `s_client`?
2. What must the server send besides the leaf?
3. Why does renewal need a reload?
4. Which TLS versions should be disabled?
5. What is a SAN?

## Summary and further reading

A certificate is a name bound to a key and signed by a chain. Inspect what is served with `s_client`, automate renewal, and reload on success.

- `man 1 openssl-s_client`, `man 1 openssl-req`, `man 1 openssl-x509`
- `man 1 certbot`

## Navigation

Previous: [Apache HTTP Server](03-apache-httpd.md)
Next: [Reverse proxy and load balancing](05-reverse-proxy-and-load-balancing.md)
Module: [Module 12 overview](README.md)
