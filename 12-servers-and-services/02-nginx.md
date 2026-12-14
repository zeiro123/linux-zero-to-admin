---
title: Nginx
module: 12
lesson: 02
difficulty: intermediate
time: 30 minutes
prerequisites: [12-01]
---

# Nginx

| | |
|---|---|
| Difficulty | Intermediate |
| Estimated time | 30 minutes |
| Prerequisites | Lesson 12.01 |

## What you will be able to do

- Serve a static site from a server block and read its logs.
- Add security headers and prove them with a header dump.
- Understand the file layout that decides which config wins.

## Why it matters

nginx is the default front end for most Linux web stacks: small, fast, and usually the TLS terminator. Reading its configuration correctly is the difference between a change that takes effect and one that silently does nothing.

## In plain language

A server block says: for these requests, serve these files, with these headers. Sites are enabled by symlinking a file into `sites-enabled`.

## Technically

`nginx -t` validates; `nginx -T` prints the full merged configuration including which file each block came from; `nginx -s reload` applies without dropping connections. Directives inherit from `http` to `server` to `location` unless overridden.

## Diagram

```mermaid
flowchart LR
    R[request] --> S{server block match}
    S -->|port and name| L[location]
    L --> F[file or proxy]
```

Port and `server_name` decide which block answers.

## Commands

### A site, verified

```bash
nginx -t
curl -sSI http://127.0.0.1:8080/ | grep -iE 'server|x-frame|x-content'
```

```text
nginx: the configuration file /etc/nginx/nginx.conf syntax is ok
nginx: configuration file /etc/nginx/nginx.conf test is successful
Server: nginx/1.28.3 (Ubuntu)
X-Frame-Options: DENY
X-Content-Type-Options: nosniff
```

Line by line: the test proves the config parses; the header dump proves the headers are actually sent, which is the check that catches a directive placed in the wrong block. `add_header ... always` is what makes the header appear on error responses too.

## Files and configuration

| Path | Purpose |
|---|---|
| `/etc/nginx/nginx.conf` | Main file |
| `/etc/nginx/sites-available/` | Site definitions |
| `/etc/nginx/sites-enabled/` | Symlinks that activate them |
| `/var/log/nginx/access.log` | Requests |
| `/var/log/nginx/error.log` | Upstream and configuration errors |

## Guided walkthrough

1. Create a site with a root and an index.

   ```bash
   sudo tee /etc/nginx/sites-available/lab >/dev/null <<'EOF'
   server {
       listen 8080;
       server_name lab.local;
       root /srv/www/lab;
       index index.html;
       add_header X-Frame-Options DENY always;
       add_header X-Content-Type-Options nosniff always;
       location / { try_files $uri $uri/ =404; }
   }
   EOF
   sudo ln -sf /etc/nginx/sites-available/lab /etc/nginx/sites-enabled/lab
   sudo nginx -t && sudo nginx -s reload
   ```

2. Prove it serves and sends headers.

   ```bash
   echo page > /srv/www/lab/index.html; curl -sSI http://127.0.0.1:8080/ | head -6
   ```

3. Show which files are loaded.

   ```bash
   nginx -T 2>/dev/null | grep -c 'configuration file'
   ```

4. Read one access line.

   ```bash
   tail -1 /var/log/nginx/access.log
   ```

## Common mistakes

### `add_header` not appearing

Cause: another `add_header` in a nested block replaces the inherited set.

Fix: repeat the headers in the nested block, or use `always` and check with `curl -I`.

### Reload does not pick up the change

Cause: the file is in `sites-available` but not linked.

Fix: `ls -l /etc/nginx/sites-enabled/`, then `nginx -T` to confirm.

### 404 for every path

Cause: `try_files` or `root` wrong, or permissions on the directory.

Fix: check the error log and the directory's execute bit for `www-data`.

### Editing `nginx.conf` for a site

Cause: it is the file everyone finds first.

Fix: one site per file under `sites-available`.

## Security notes

- Remove the default site; it advertises the version and accepts unknown hostnames.
- `server_tokens off` hides the version string.
- TLS belongs here (lesson 12.04); plain HTTP should redirect.
- Configuration files are root-owned; a writable include is remote code execution.

## Who uses this

- System administrators: web front ends.
- DevOps engineers: ingress and static hosting.
- Network engineers: reverse proxying to appliances.
- Security practitioners: header hardening and TLS.
- Support staff: 404 and 502 triage.

## Debian and RHEL differences

| Item | Debian family | RHEL family |
|---|---|---|
| Site dirs | `sites-available` / `sites-enabled` | `/etc/nginx/conf.d/*.conf` |
| Package | `nginx` | `nginx` |
| Service user | `www-data` | `nginx` |

## Exercises

**Beginner.** Serve a static page on a non-default port and fetch it.

**Intermediate.** Add two security headers and prove them with `curl -I`, including on a 404.

**Challenge.** Configure two server blocks on one port with different names and explain which answers a request without a matching `Host` header.

## Knowledge check

1. What does `nginx -t` check?
2. What does `nginx -T` add?
3. How is a site enabled?
4. Why use `always` with `add_header`?
5. Which log shows upstream errors?

## Summary and further reading

nginx is server blocks plus a reload. Validate, prove with a header dump, and keep one file per site.

- `man 8 nginx`, nginx documentation: <https://nginx.org/en/docs/>
- `man 5 nginx.conf` where packaged

## Navigation

Previous: [The service lifecycle](01-the-service-lifecycle.md)
Next: [Apache HTTP Server](03-apache-httpd.md)
Module: [Module 12 overview](README.md)
