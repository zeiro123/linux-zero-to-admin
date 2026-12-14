---
title: PostgreSQL basics
module: 12
lesson: 09
difficulty: intermediate
time: 35 minutes
prerequisites: [12-08]
---

# PostgreSQL basics

| | |
|---|---|
| Difficulty | Intermediate |
| Estimated time | 35 minutes |
| Prerequisites | Lesson 12.08 |

## What you will be able to do

- Create a role and a database, and connect as that role.
- Read `pg_hba.conf` and know which line admitted a connection.
- Take and verify a logical backup.

## Why it matters

PostgreSQL's authentication is a file of rules evaluated top to bottom, and its listening address is a separate setting. Most "cannot connect" cases are one of those two, not a network problem.

## In plain language

A cluster serves databases. Roles are accounts; databases are owned by roles. `pg_hba.conf` decides how a client may authenticate, per address and database.

## Technically

`local` lines apply to Unix sockets, `host` to TCP. Methods: `peer` (match the OS user), `scram-sha-256` (password), `trust` (never on a network). `listen_addresses` decides which addresses the server binds.

## Diagram

```mermaid
flowchart LR
    C[client] --> H{pg_hba match}
    H -->|peer via socket| D[database]
    H -->|scram over TCP| D
    H -->|no match| X[rejected]
```

First matching line wins; order matters.

## Commands

### Role, database, and a backup

```bash
su postgres -c "psql -tAc \"CREATE ROLE app LOGIN PASSWORD 'appsecret';\""
su postgres -c "psql -tAc 'CREATE DATABASE appdb OWNER app;'"
su postgres -c "pg_dump -d appdb -f /tmp/appdb.sql" && ls -l /tmp/appdb.sql | awk '{print $5, $9}'
```

```text
CREATE ROLE
CREATE DATABASE
2026 /tmp/appdb.sql
```

Line by line: the role can log in but owns nothing yet; the database is owned by it, so it can create objects inside. `pg_dump` wrote a 2026-byte plain SQL file, which is the backup you can read and restore individually.

### The rules that admit you

```bash
grep -vE '^\s*#|^\s*$' /etc/postgresql/18/main/pg_hba.conf | head -6
```

```text
local   all             postgres                                peer
local   all             all                                     peer
host    all             all             127.0.0.1/32            scram-sha-256
host    all             all             ::1/128                 scram-sha-256
local   replication     all                                     peer
host    replication     all             127.0.0.1/32            scram-sha-256
```

Line by line: local socket connections use `peer`, so the OS user must match the database role; TCP on loopback requires a password. A remote client with no matching `host` line is rejected regardless of credentials.

## Files and configuration

| Path | Purpose |
|---|---|
| `/etc/postgresql/<v>/main/pg_hba.conf` | Authentication rules |
| `/etc/postgresql/<v>/main/postgresql.conf` | `listen_addresses`, memory |
| `/var/lib/postgresql/<v>/main/` | Data directory |
| `pg_dump`, `pg_restore` | Logical backup |
| `pg_basebackup` | Physical backup |

## Guided walkthrough

1. Create and verify a role.

   ```bash
   su postgres -c "psql -tAc \"select rolname, rolcanlogin from pg_roles where rolname='app';\""
   ```

2. Create objects as that role through the socket as postgres.

   ```bash
   su postgres -c "psql -d appdb -tAc 'CREATE TABLE items(id serial primary key); SELECT count(*) FROM items;'"
   ```

3. Dump and check the dump mentions the table.

   ```bash
   su postgres -c "pg_dump -d appdb -f /tmp/appdb.sql"; grep -c 'CREATE TABLE' /tmp/appdb.sql
   ```

4. Test a connection that should be refused.

   ```bash
   psql "host=127.0.0.1 dbname=appdb user=app password=wrong" -c 'select 1' 2>&1 | tail -1
   ```

## Common mistakes

### `peer` failure over TCP

Cause: `peer` only works on a local socket.

Fix: use `host` lines with `scram-sha-256` for TCP.

### Server not listening remotely

Cause: `listen_addresses` defaults to localhost.

Fix: set it and reload; also open the firewall deliberately.

### Restoring a dump into the wrong owner

Cause: `psql` as another role.

Fix: `pg_restore --role` or set ownership explicitly; otherwise objects belong to whoever restored them.

### Backups never restored

Cause: the dump exists, so it must work.

Fix: restore into a scratch database on a schedule. An untested backup is a rumour.

## Security notes

- `trust` in `pg_hba.conf` on any network line is a finding.
- The superuser `postgres` should not be used by applications.
- Grant the minimum: `GRANT SELECT, INSERT ON ...` rather than ownership where possible.
- Dumps contain data in clear text; treat them as sensitive and encrypt at rest.

## Who uses this

- System administrators: application databases.
- DevOps engineers: migrations and backups.
- Network engineers: inventory databases.
- Security practitioners: authentication review.
- Support staff: connection failures.

## Debian and RHEL differences

| Item | Debian family | RHEL family |
|---|---|---|
| Config root | `/etc/postgresql/<v>/main` | `/var/lib/pgsql/data` |
| Start | `pg_ctlcluster` | `systemctl start postgresql` |
| Package | `postgresql` | `postgresql-server` |

## Exercises

**Beginner.** Create a role and a database and connect over the local socket.

**Intermediate.** Explain which `pg_hba.conf` line admits a TCP connection from the same host.

**Challenge.** Design roles for an application with read-only reporting access and a migration account, and write the grants.

## Knowledge check

1. What does `peer` require?
2. Which file decides how a client may authenticate?
3. Which setting controls remote listening?
4. What does `pg_dump` produce?
5. Why restore-test a backup?

## Summary and further reading

PostgreSQL access is `pg_hba.conf` plus `listen_addresses`; ownership is roles and databases. Dump, verify, and restore somewhere harmless.

- `man 1 psql`, `man 5 pg_hba.conf`, `man 1 pg_dump`
- PostgreSQL documentation: <https://www.postgresql.org/docs/>

## Navigation

Previous: [A file server](08-file-server.md)
Next: [MariaDB basics](10-mariadb.md)
Module: [Module 12 overview](README.md)
