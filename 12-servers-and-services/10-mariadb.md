---
title: MariaDB basics
module: 12
lesson: 10
difficulty: intermediate
time: 30 minutes
prerequisites: [12-09]
---

# MariaDB basics

| | |
|---|---|
| Difficulty | Intermediate |
| Estimated time | 30 minutes |
| Prerequisites | Lesson 12.09 |

## What you will be able to do

- Create a database and a user with narrow grants.
- Read the grants back and verify them.
- Take a logical dump and know what it does not include.

## Why it matters

MySQL-family grants are famously easy to over-grant: `GRANT ALL ON *.*` is one keystroke from `GRANT SELECT ON appdb.*`. Reading grants back is the habit that catches it.

## In plain language

A user is `name@host` — the host matters. Privileges are granted per database or per table, and `FLUSH PRIVILEGES` is only needed when you edit grant tables directly.

## Technically

`bind-address` decides who can reach the server; on packaged installs it defaults to `127.0.0.1`. `mariadb-dump` writes logical SQL including `CREATE TABLE` but not the `mysql` system schema unless asked.

## Diagram

```mermaid
flowchart LR
    U["app@localhost"] --> G{grant check}
    G -->|SELECT, INSERT on appdb| T[tables]
    G -->|no grant| D[denied]
```

Host in the account name is part of the identity.

## Commands

### Grants and their proof

```bash
mariadb -e "SHOW GRANTS FOR 'app'@'localhost';"
```

```text
GRANT USAGE ON *.* TO `app`@`localhost` IDENTIFIED BY PASSWORD '*MASKED'
GRANT SELECT, INSERT ON `appdb`.* TO `app`@`localhost`
```

Line by line: `USAGE` means "no privileges, but the account exists" — it is what `CREATE USER` produces. The second line is the real grant, scoped to one database. Seeing both makes the effective rights obvious, which is the point of reading them back.

### Bind address and dump

```bash
grep -E '^(bind-address|skip-networking)' /etc/mysql/mariadb.conf.d/50-server.cnf
mariadb-dump appdb > /tmp/appdb-maria.sql && ls -l /tmp/appdb-maria.sql | awk '{print $5, $9}'
```

```text
bind-address            = 127.0.0.1
2046 /tmp/appdb-maria.sql
```

Line by line: the server listens on loopback only, which is the safe default and the first thing to check when a remote client cannot connect. The dump is 2046 bytes and contains the schema for the test database.

## Files and configuration

| Path | Purpose |
|---|---|
| `/etc/mysql/mariadb.conf.d/` | Server configuration |
| `/var/lib/mysql/` | Data directory |
| `/var/log/mysql/error.log` | Startup and query errors |
| `mariadb-dump`, `mysql` (client) | Backup and client |

## Guided walkthrough

1. Create a database, user and narrow grant.

   ```bash
   mariadb -e "CREATE DATABASE appdb; CREATE USER 'app'@'localhost' IDENTIFIED BY 'appsecret'; GRANT SELECT, INSERT ON appdb.* TO 'app'@'localhost';"
   ```

2. Read the grants back.

   ```bash
   mariadb -e "SHOW GRANTS FOR 'app'@'localhost';"
   ```

3. Prove the grant boundary.

   ```bash
   mariadb -u app -pappsecret appdb -e 'CREATE TABLE x(i int);' 2>&1 | tail -1
   ```

4. Dump and inspect.

   ```bash
   mariadb-dump appdb > /tmp/d.sql; grep -c 'CREATE TABLE' /tmp/d.sql
   ```

## Common mistakes

### `Access denied for user 'app'@'localhost'`

Cause: the account exists as `app@%` or `app@127.0.0.1`, not `localhost`, or the password is wrong.

Fix: `SELECT user, host FROM mysql.user WHERE user='app';` — host is part of the identity.

### Server unreachable remotely

Cause: `bind-address = 127.0.0.1`.

Fix: change it deliberately, then firewall the port; do not open 3306 to the world.

### Dump restored without the database

Cause: `mariadb-dump` does not include `CREATE DATABASE` by default.

Fix: `--databases` includes it; otherwise create it first.

### `FLUSH PRIVILEGES` expected after GRANT

Cause: habit from editing tables by hand.

Fix: statements take effect immediately; flush is for direct table edits.

## Security notes

- Grant per database and per operation; `ALL ON *.*` is admin access.
- `bind-address` plus firewall; never expose 3306 publicly.
- Dumps are plain text with data in them.
- `mysql.user` contains password hashes; protect the data directory.

## Who uses this

- System administrators: web application databases.
- DevOps engineers: local development and migrations.
- Network engineers: tooling databases.
- Security practitioners: grant review.
- Support staff: access-denied triage.

## Debian and RHEL differences

| Item | Debian family | RHEL family |
|---|---|---|
| Service | `mariadb` | `mariadb` |
| Config | `/etc/mysql/mariadb.conf.d` | `/etc/my.cnf.d` |
| Socket auth | `unix_socket` for root | same |

## Exercises

**Beginner.** Create a user and show its grants.

**Intermediate.** Prove that the grant boundary blocks a `CREATE TABLE`.

**Challenge.** Design accounts for a web application, a reporting tool and an administrator, with the minimum grants each needs.

## Knowledge check

1. What does `USAGE` mean in a grant?
2. Why does the host matter in a user name?
3. What does `bind-address` control?
4. Does `mariadb-dump` include `CREATE DATABASE` by default?
5. When is `FLUSH PRIVILEGES` needed?

## Summary and further reading

Users are `name@host`; grants are scoped and should be read back. Keep the bind address local, and test both the allowed and the refused operation.

- `man 1 mariadb`, `man 1 mariadb-dump`
- MariaDB documentation: <https://mariadb.com/kb/en/documentation/>

## Navigation

Previous: [PostgreSQL basics](09-postgresql.md)
Next: [Mail concepts](11-mail-concepts.md)
Module: [Module 12 overview](README.md)
