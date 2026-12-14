---
title: scp and sftp
module: 10
lesson: 05
difficulty: beginner
time: 20 minutes
prerequisites: [10-04]
---

# scp and sftp

| | |
|---|---|
| Difficulty | Beginner |
| Estimated time | 20 minutes |
| Prerequisites | Lesson 10.04 |

## What you will be able to do

- Copy files and trees with `scp`, including remote to remote.
- Use `sftp` interactively and in batch mode for repetitive work.
- Explain why `scp` is legacy and when `rsync` is the better tool.
- Preserve permissions and timestamps deliberately.

## Why it matters

Copying a file to a server is a daily action, and the differences between `scp`, `sftp` and `rsync` decide whether a transfer is resumable, incremental or silent about failure.

`scp` is still fine for one file; it is the wrong tool for a tree you will sync again tomorrow.

## In plain language

`scp` copies over SSH. `sftp` is an interactive file session over SSH. `rsync` compares and transfers only what changed.

All three use the same authentication and the same `~/.ssh/config` aliases.

## Technically

Modern OpenSSH implements `scp` over the SFTP protocol by default; the original SCP protocol is deprecated and enabled with `-O`. That matters because remote-to-remote `scp` no longer streams through the client, and because `-O` can be needed for very old servers.

`sftp` supports `get`, `put`, `ls`, `mkdir`, `chmod`, `rename`, and `-b` for batch files, which makes it scriptable without interactive prompts.

## Diagram

```mermaid
flowchart LR
    L[local file] --> S[ssh transport]
    S --> R[remote file]
    T["rsync: compare, then transfer deltas"] --> S
```

All share the transport; only rsync compares first.

## Commands

### One file, one directory

```bash
scp /srv/data/f1.txt root@127.0.0.1:/tmp/f1-copy.txt
scp -r /srv/data root@127.0.0.1:/tmp/
```

```text
hello-scp
f1.txt
sub
```

Line by line: the first line shows the file content after the copy, proving it arrived. `-r` copies the directory itself, so `/tmp/data` appears rather than its contents being merged into `/tmp`.

### Batch sftp

```bash
printf 'put /srv/data/f1.txt /tmp/f1-sftp.txt\nls -l /tmp/f1-sftp.txt\nbye\n' | sftp -b - root@127.0.0.1
```

```text
sftp> ls -l /tmp/f1-sftp.txt
-rw-r--r--    ? root     root           10 Dec 14 07:42 /tmp/f1-sftp.txt
sftp> bye
```

Line by line: `-b` reads commands from a file or standard input and stops on the first error unless prefixed with `-`; the listing confirms the upload with mode, owner and size.

## Files and configuration

| Item | Purpose |
|---|---|
| `scp -p` | Preserve mode and timestamps |
| `scp -O` | Force the legacy SCP protocol |
| `sftp -b file` | Batch mode |
| `sftp -P port` | Port, capital P |
| `scp -P port` | Port, capital P |
| `~/.ssh/config` | Applies to both |

## Guided walkthrough

1. Copy a file and a tree.

   ```bash
   scp -p ./file.txt host:/tmp/
   scp -r ./dir host:/tmp/
   ```

2. Prove preservation with `-p`.

   ```bash
   ls -l --time-style=full-iso ./file.txt; ssh host 'ls -l --time-style=full-iso /tmp/file.txt'
   ```

3. Use sftp non-interactively.

   ```bash
   printf 'mkdir /tmp/batch\nput ./file.txt /tmp/batch/file.txt\nbye\n' | sftp -b - host
   ```

4. Compare with rsync on the same tree and note the transfer volume.

   ```bash
   rsync -a --stats ./dir/ host:/tmp/dir/ | grep -E 'Total bytes sent|Number of files'
   ```

## Common mistakes

### Port flag confusion

Cause: `ssh` uses `-p`, `scp` uses `-P`.

Fix: `scp -P 2222`. Lowercase `-p` means preserve in scp.

### Assumed resumability

Cause: the transfer looked like a copy.

Fix: `scp` restarts from zero. `rsync --partial --append-verify` is the resumable option.

### Recursive copy that flattens the tree

Cause: trailing slashes mean different things to different tools.

Fix: `scp -r dir host:/tmp/` creates `/tmp/dir`; for rsync, a trailing slash on the source copies contents.

### Silent failure in scripts

Cause: exit codes were not checked.

Fix: check `$?` and use `set -e`; sftp in batch mode stops on error by default.

## Security notes

- Copies over `scp`/`sftp` inherit your access; a compromised key copies whatever it can read.
- `scp` between two remote hosts may route data through the client, which is a data exposure if the client is untrusted.
- Debug output with `-v` can print paths and usernames; scrub before sharing.
- File permissions are not preserved by default, so a copied private key may arrive world-readable.

## Who uses this

- System administrators: ad hoc transfers.
- DevOps engineers: artifacts in pipelines, usually with rsync.
- Network engineers: device configuration files.
- Security practitioners: evidence collection.
- Support staff: "just get the file off the server".

## Debian and RHEL differences

| Item | Debian family | RHEL family |
|---|---|---|
| `scp`, `sftp` | `openssh-client` | `openssh-clients` |
| Default protocol | SFTP | SFTP |
| Legacy `-O` | supported | supported |

## Exercises

**Beginner.** Copy a file with and without `-p` and compare timestamps.

**Intermediate.** Write an sftp batch file that creates a directory, uploads two files and lists the result.

**Challenge.** A 4 GiB file transfer keeps failing at 90 percent. Explain why `scp` is the wrong tool and write the command you would use instead.

## Knowledge check

1. Which protocol does modern `scp` use underneath?
2. Which flag preserves timestamps?
3. What does `sftp -b` do?
4. Why is `scp` unsuitable for large resumable transfers?
5. What does a trailing slash mean to rsync?

## Summary and further reading

`scp` for one file, `sftp` for scripted transfers, `rsync` for anything repeated. Port flags differ, preserve is explicit, and nothing here compares content before sending.

- `man 1 scp`, `man 1 sftp`
- `man 1 rsync`

## Navigation

Previous: [Hardening sshd](04-sshd-hardening.md)
Next: [rsync](06-rsync.md)
Module: [Module 10 overview](README.md)
