---
title: rsync
module: 10
lesson: 06
difficulty: intermediate
time: 35 minutes
prerequisites: [10-05]
---

# rsync

| | |
|---|---|
| Difficulty | Intermediate |
| Estimated time | 35 minutes |
| Prerequisites | Lesson 10.05 |

## What you will be able to do

- Explain how rsync decides what to transfer.
- Use `-a`, `--delete` and `--dry-run` correctly and understand the risk of each.
- Exclude paths deliberately and check the result.
- Build a snapshot-style backup with hard links.

## Why it matters

`rsync` is the tool for anything you do twice: deployments, backups, migrations. It transfers only differences, can resume, can delete extraneous files, and can keep space-efficient snapshots.

`--delete` is also one of the few flags that can destroy data on the receiving side in a single run.

## In plain language

rsync compares source and destination, sends only what is missing or different, then optionally removes files at the destination that no longer exist at the source.

`--dry-run` shows the plan without doing it.

## Technically

The default algorithm splits files into blocks and compares checksums, so it can transfer only changed parts of large files. Over SSH it runs a remote rsync process.

| Flag | Meaning |
|---|---|
| `-a` | Archive: recursive, preserves mode, owner, group, times, links |
| `-v` | Verbose, and needed to see `--dry-run` output |
| `--delete` | Remove destination files absent from source |
| `--exclude` | Skip matching paths |
| `--partial` | Keep partial transfers for resume |
| `--link-dest` | Hard-link unchanged files from a previous run |

## Diagram

```mermaid
flowchart LR
    S[source tree] --> C{compare}
    D[destination tree] --> C
    C -->|missing or different| T[transfer]
    C -->|same| K[skip]
    C -->|only in destination, --delete| X[remove]
```

Comparison drives everything, including deletion.

## Commands

### Dry run, then real

```bash
mkdir -p /srv/src /srv/dst
echo a > /srv/src/a.txt; echo b > /srv/src/b.txt; echo stale > /srv/dst/old.txt
rsync -a --delete --dry-run -e 'ssh -p 2222' /srv/src/ root@127.0.0.1:/srv/dst/
rsync -a --delete -e 'ssh -p 2222' /srv/src/ root@127.0.0.1:/srv/dst/; ls /srv/dst
```

```text
a.txt
b.txt
```

Line by line: the dry run printed absolutely nothing, and that is the trap this lesson exists to flag. `--dry-run` without `-v` produces no output at all for a run whose only action is a deletion, so it looks like "nothing to do". The real run then removed `old.txt` and the `ls` proves it. Add `-v` and the dry run would have said `deleting old.txt` before you committed to it.

### Excluding paths

```bash
rsync -a --delete --exclude 'cache/' -e 'ssh -p 2222' /srv/src/ root@127.0.0.1:/srv/dst/
```

Line by line: `cache/` with a trailing slash matches directories anywhere; without it, a file named `cache` would match too. Excluded paths are also protected from `--delete`, which is usually what you want and occasionally is not.

### Statistics you can quote

```bash
rsync -a --stats -e 'ssh -p 2222' /srv/src/ root@127.0.0.1:/srv/dst/ | grep -E 'Number of files|Total file size|sent'
```

```text
Number of files: 5 (reg: 3, dir: 2)
Total file size: 9 bytes
Total bytes sent: 200
sent 200 bytes  received 39 bytes  478.00 bytes/sec
```

Line by line: `Total bytes sent` is the actual transfer, which is how you prove that a second run transferred almost nothing.

## Files and configuration

| Path | Purpose |
|---|---|
| `/etc/rsyncd.conf` | Daemon mode configuration |
| `--rsync-path` | Remote rsync binary path |
| `--exclude-from=FILE` | Pattern list |
| `--link-dest=DIR` | Hard-link base for snapshots |

## Guided walkthrough

1. Prove incremental behaviour.

   ```bash
   rsync -a --stats src/ dst/ | grep 'Total bytes sent'
   rsync -a --stats src/ dst/ | grep 'Total bytes sent'
   ```

2. See what `--delete` would do before doing it.

   ```bash
   rsync -av --delete --dry-run src/ dst/
   ```

3. Exclude and verify.

   ```bash
   rsync -av --exclude '*.log' src/ dst/; find dst -name '*.log' | head
   ```

4. Snapshot with hard links.

   ```bash
   rsync -a --link-dest=/backup/current /srv/data/ /backup/2026-12-14/
   du -sh /backup/current /backup/2026-12-14
   ```

## Common mistakes

### `--delete` and a trailing slash in the wrong place

Cause: `src` and `src/` differ.

Fix: `src/` copies contents; `src` copies the directory. Getting it wrong with `--delete` removes everything at the destination.

### Silent dry run

Cause: no `-v`.

Fix: always `-av --dry-run --delete`.

### Ownership changed by a root-run rsync

Cause: `-a` preserves owner as root.

Fix: use `--no-owner --no-group` when copying to a differently mapped destination.

### Excluded files still deleted

Cause: assumptions about exclusion versus protection.

Fix: exclusions protect from deletion too; check with `--dry-run -v`.

## Security notes

- rsync over SSH uses your key; a backup job's key is a credential to protect like any other.
- `--delete` from a compromised source empties the destination; run backups read-only from the destination side where possible.
- Hard-link snapshots share inodes, so a corrupted file affects every snapshot that links to it.
- `rsync daemon` mode is unauthenticated unless configured with secrets; prefer SSH.

## Who uses this

- System administrators: backups and migrations.
- DevOps engineers: deployment sync and artifact distribution.
- Network engineers: config collection.
- Security practitioners: evidence copying without altering timestamps.
- Support staff: the answer to "copy this tree properly".

## Debian and RHEL differences

| Item | Debian family | RHEL family |
|---|---|---|
| Package | `rsync` | `rsync` |
| Default daemon config | `/etc/rsyncd.conf` | `/etc/rsyncd.conf` |
| `--link-dest` | supported | supported |

## Exercises

**Beginner.** Sync a tree twice and show that the second run transferred almost nothing.

**Intermediate.** Use `--dry-run -v --delete` to predict a deletion, then apply it.

**Challenge.** Build a daily snapshot scheme with `--link-dest` that keeps seven days, and state the failure mode of hard-link snapshots.

## Knowledge check

1. How does rsync decide what to send?
2. What does `-a` include?
3. Why does a dry run print nothing without `-v`?
4. What does a trailing slash on the source mean?
5. What does `--link-dest` create?

## Summary and further reading

rsync compares, transfers differences, optionally deletes. Trailing slashes change meaning, dry runs need `-v`, and `--delete` deserves a rehearsal every time.

- `man 1 rsync`
- `man 5 rsyncd.conf`

## Navigation

Previous: [scp and sftp](05-scp-and-sftp.md)
Next: [Tunnels and port forwarding](07-tunnels-and-port-forwarding.md)
Module: [Module 10 overview](README.md)
