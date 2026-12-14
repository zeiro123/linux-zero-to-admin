# Lab 04: Install, secure and back up PostgreSQL

| | |
|---|---|
| Module | 12 |
| Time | 35 minutes |
| Environment | VM or container with PostgreSQL |

## Goal

Create a role and database, restrict access, dump, and restore into a scratch database to prove the backup works.

## Tasks

1. Create a login role and a database owned by it.
2. Create a table with two rows as that owner.
3. Show the `pg_hba.conf` lines that admit local socket and TCP connections.
4. Dump the database and record its size.
5. Restore into a new database and prove the row count matches.
6. Explain which connection methods would be refused, and why.

## Hints

<details>
<summary>Hint 1</summary>

`su postgres -c "psql ..."` uses the peer authentication path.

</details>

<details>
<summary>Hint 2</summary>

`pg_dump -d appdb -f file.sql` then `psql -d restored -f file.sql`.

</details>

<details>
<summary>Hint 3</summary>

`listen_addresses` decides whether TCP is offered at all.

</details>

## Verification

```bash
su postgres -c "psql -d appdb -tAc 'select count(*) from items;'"
su postgres -c "psql -d restored -tAc 'select count(*) from items;'"
ls -l /tmp/appdb.sql
```

Expected: identical counts from both databases and a non-empty dump file.

## Solution

```bash
su postgres -c "psql -tAc \"CREATE ROLE app LOGIN PASSWORD 'appsecret';\""
su postgres -c "psql -tAc 'CREATE DATABASE appdb OWNER app;'"
su postgres -c "psql -d appdb -tAc 'CREATE TABLE items(id serial primary key, name text); INSERT INTO items(name) VALUES (\$\$a\$\$), (\$\$b\$\$);'"
su postgres -c "pg_dump -d appdb -f /tmp/appdb.sql"
su postgres -c "psql -tAc 'CREATE DATABASE restored OWNER app;'"
su postgres -c "psql -d restored -f /tmp/appdb.sql" >/dev/null
su postgres -c "psql -d restored -tAc 'select count(*) from items;'"
```

## Cleanup

```bash
su postgres -c "psql -tAc 'DROP DATABASE restored;'"; sudo rm -f /tmp/appdb.sql
```
