# Module 12: Servers and services

Install, configure, secure and troubleshoot the services a Linux server actually runs.

## Objectives

By the end of this module you can:

- Take any service through install, configure, validate, start, enable, document.
- Serve web content over TLS and put an application behind a proxy.
- Run authoritative DNS, a DHCP scope, a database and a proxy.
- Diagnose a failing service from evidence instead of restarts.

## Prerequisites

- Module 11

## Time

About 20 hours for lessons and labs at an average pace.

## Lessons

| # | Lesson | Topics |
|---|---|---|
| 01 | [The service lifecycle](01-the-service-lifecycle.md) | the six-step checklist |
| 02 | [Nginx](02-nginx.md) | server blocks, headers, logs |
| 03 | [Apache HTTP Server](03-apache-httpd.md) | virtual hosts, modules, directory grants |
| 04 | [TLS certificates](04-tls-certificates.md) | chain, CSR, ACME, `s_client` |
| 05 | [Reverse proxy and load balancing](05-reverse-proxy-and-load-balancing.md) | headers, 502 causes, balancing |
| 06 | [A DNS server with BIND](06-dns-server-bind.md) | zones, serials, transfers |
| 07 | [A DHCP server](07-dhcp-server.md) | scopes, reservations, validation |
| 08 | [A file server](08-file-server.md) | NFS and SMB share design |
| 09 | [PostgreSQL basics](09-postgresql.md) | roles, pg_hba, dumps |
| 10 | [MariaDB basics](10-mariadb.md) | grants, bind address, dumps |
| 11 | [Mail concepts](11-mail-concepts.md) | SMTP flow, SPF, DKIM, DMARC |
| 12 | [Time synchronisation with chrony](12-ntp-and-chrony.md) | offsets, stepping, serving time |
| 13 | [A forward proxy with Squid](13-forward-proxy.md) | ACLs, cache results, abuse risk |
| 14 | [Directory services with LDAP and FreeIPA](14-ldap-and-freeipa.md) | DNs, binds, integration |
| 15 | [Troubleshooting services](15-troubleshooting-services.md) | the six-step loop |

## Labs

| Lab | What it builds |
|---|---|
| [Lab 01: nginx site with TLS](labs/lab-01-nginx-site-with-tls.md) | a TLS site with headers on errors too |
| [Lab 02: Reverse proxy](labs/lab-02-reverse-proxy.md) | a proxy and a diagnosed 502 |
| [Lab 03: Authoritative DNS](labs/lab-03-authoritative-dns.md) | a zone with serial discipline |
| [Lab 04: Database backup](labs/lab-04-database-backup.md) | a dump and a proven restore |

## Assessment

- [Exercises](exercises.md): fourteen tasks, three tiers
- [Solutions](solutions.md): worked answers, including the quiz
- [Quiz](quiz.md): twenty questions
- [Cheat sheet](cheatsheet.md): one page of commands

## What comes next

[Module 13: Security](../13-security/README.md). Feeds projects 06, 08 and 12.

Back to the [repository overview](../README.md) or the [curriculum](../CURRICULUM.md).
