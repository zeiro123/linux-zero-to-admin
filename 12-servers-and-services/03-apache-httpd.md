---
title: Apache HTTP Server
module: 12
lesson: 03
difficulty: intermediate
time: 30 minutes
prerequisites: [12-02]
---

# Apache HTTP Server

| | |
|---|---|
| Difficulty | Intermediate |
| Estimated time | 30 minutes |
| Prerequisites | Lesson 12.02 |

## What you will be able to do

- Serve a virtual host and prove the response and headers.
- Tell what `a2ensite`, `a2enmod` and `configtest` each change.
- Diagnose the two most common fresh-install failures.

## Why it matters

Apache is still everywhere: legacy applications, packaged web apps, and .htaccess-driven deployments. Its module system and per-directory permissions are different enough from nginx that assumptions cause outages.

## In plain language

A virtual host binds a name to a document root. Modules add features. `a2ensite` and `a2enmod` create symlinks; `configtest` proves the result parses.

## Technically

Directories outside the default are denied unless a `<Directory>` block grants access — that is the 403 in this lesson. `a2enmod headers` is needed before `Header` directives work. `apache2ctl -S` lists virtual hosts and the default document root.

## Diagram

```mermaid
flowchart LR
    V[VirtualHost *:8082] --> D[DocumentRoot]
    D --> P{Directory grant?}
    P -->|no| F[403 Forbidden]
    P -->|yes| S[200 OK]
```

The directory grant is the step everyone forgets.

## Commands

### A virtual host that actually serves

```bash
apache2ctl configtest
curl -sSI http://127.0.0.1:8082/ | grep -iE 'HTTP/|x-frame'
```

```text
Syntax OK
HTTP/1.1 200 OK
X-Frame-Options: DENY
```

Line by line: `configtest` returned `Syntax OK`; the response is 200 and carries the header, which only works because `headers` was enabled and because a `<Directory>` block granted access. Without that block the same request returned 403, which is what the first attempt produced.

## Files and configuration

| Path | Purpose |
|---|---|
| `/etc/apache2/sites-available/` | Virtual host definitions |
| `/etc/apache2/sites-enabled/` | Enabled symlinks |
| `/etc/apache2/mods-enabled/` | Enabled modules |
| `/etc/apache2/ports.conf` | Listening ports |
| `/var/log/apache2/` | Access and error logs |

## Guided walkthrough

1. Enable the headers module and a site.

   ```bash
   sudo a2enmod headers; sudo a2ensite lab; sudo apache2ctl configtest
   ```

2. Grant access to a non-default document root.

   ```bash
   sudo tee -a /etc/apache2/sites-available/lab.conf >/dev/null <<'EOF'
   <Directory /srv/www/lab>
       Require all granted
   </Directory>
   EOF
   sudo apache2ctl configtest && sudo systemctl reload apache2
   ```

3. Prove the response.

   ```bash
   curl -sSI http://127.0.0.1:8082/ | head -4
   ```

4. Read the log line.

   ```bash
   tail -1 /var/log/apache2/lab-access.log
   ```

## Common mistakes

### 403 on a document root outside `/var/www`

Cause: the default `<Directory />` policy denies everything.

Fix: add a `<Directory>` block with `Require all granted`.

### `Invalid command 'Header'`

Cause: the module is not enabled.

Fix: `a2enmod headers`, then reload.

### Logs fail to open in a container

Cause: `/run/apache2` or the log directory is missing.

Fix: create them, or run under the packaged service.

### Editing `ports.conf` and `sites-available` inconsistently

Cause: both look like configuration.

Fix: ports in `ports.conf`, hosts in `sites-available`; `apache2ctl -S` shows the result.

## Security notes

- `AllowOverride All` lets `.htaccess` change behaviour, which is convenient and hard to audit; disable it where possible.
- `ServerTokens` and `ServerSignature` leak version information.
- Directory listings (`Options Indexes`) expose files; disable them.
- Enable only the modules you need; each one is code in the request path.

## Who uses this

- System administrators: legacy and packaged applications.
- DevOps engineers: PHP stacks behind Apache.
- Network engineers: vendor tools that assume Apache.
- Security practitioners: module and .htaccess review.
- Support staff: 403 triage.

## Debian and RHEL differences

| Item | Debian family | RHEL family |
|---|---|---|
| Site tooling | `a2ensite`, `a2enmod` | manual `conf.d`, `LoadModule` |
| Service | `apache2` | `httpd` |
| Config root | `/etc/apache2` | `/etc/httpd` |

## Exercises

**Beginner.** Serve a page on a second port and fetch it.

**Intermediate.** Disable and re-enable a module, proving the directive stops and starts working.

**Challenge.** Explain why a new document root returns 403, and write the minimal configuration that fixes it without opening the whole filesystem.

## Knowledge check

1. What does `a2ensite` do?
2. Why does a non-default document root return 403?
3. What enables `Header` directives?
4. What does `configtest` check?
5. Which directive exposes directory listings?

## Summary and further reading

Apache is virtual hosts plus modules plus directory permissions. Enable, grant, validate, reload — in that order.

- `man 8 apache2`, `man 5 apache2.conf`
- Apache documentation: <https://httpd.apache.org/docs/>

## Navigation

Previous: [Nginx](02-nginx.md)
Next: [TLS certificates](04-tls-certificates.md)
Module: [Module 12 overview](README.md)
