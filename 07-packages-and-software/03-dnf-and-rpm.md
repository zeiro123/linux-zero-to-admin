---
title: dnf and rpm
module: 07
lesson: 03
difficulty: beginner
time: 30 minutes
prerequisites: [07-02]
---

# dnf and rpm

| | |
|---|---|
| Difficulty | Beginner |
| Estimated time | 30 minutes |
| Prerequisites | Lesson 07.02 |

## What you will be able to do

- Install, remove and update with `dnf` and query with `rpm`.
- Use `dnf history` to see and reverse what changed.
- Verify a package's files against its recorded checksums.
- Explain module streams and when they matter.

## Why it matters

The RHEL family records every transaction with an id and a reason, which makes `dnf history undo` possible after a bad update. That single capability is often the difference between a rollback and a rebuild.

`rpm -V` is the fastest way to answer "has anything changed on disk since this package was installed", which is a compromise check, not just a packaging one.

## In plain language

dnf is the front end that downloads packages and resolves dependencies; rpm is the tool that unpacks them and answers questions about what is installed.

The history is a transaction log of everything dnf did.

## Technically

- `dnf install`, `remove`, `upgrade`, `distro-sync`, `check-update`, `repoquery`
- `dnf history` lists transactions; `dnf history info ID` shows details; `dnf history undo ID` reverses one
- `rpm -qa` lists all; `-qf` names the owner of a file; `-ql` lists contents; `-qi` shows metadata; `-V` verifies files
- Module streams select between major versions of the same package name (`dnf module list`), relevant for application runtimes
- `dnf config-manager` adds and disables repositories

## Diagram

```mermaid
flowchart LR
    D[dnf] --> T[Transaction]
    T --> R[rpm database]
    T --> H[(history)]
    H --> U["history undo"]
    R --> V["rpm -V verify"]
```

Every change is a recorded transaction, which is what makes undo and verification possible.

## Commands

### Repositories and install

```bash
dnf -q repolist | head -5
dnf -y -q install bc
rpm -q bc
```

```text
extras    Rocky Linux 10 - Extras
bc-1.07.1-23.el10.x86_64
```

Line by line: `repolist` shows which repositories are enabled; the install is quiet; `rpm -q` confirms the exact name-version-release-architecture string. That NEVRA string is how RHEL identifies a package, and it is what you quote in a ticket.

### Metadata and contents

```bash
rpm -qi bc | head -6
rpm -ql bc | head -4
rpm -qf /usr/bin/bc
```

```text
Name        : bc
Version     : 1.07.1
Release     : 23.el10
Architecture: x86_64
Install Date: Sun Dec 13 17:54:41 2026
/usr/bin/bc
/usr/bin/dc
/usr/lib/.build-id
/usr/lib/.build-id/8a
bc-1.07.1-23.el10.x86_64
```

Line by line: `-qi` gives name, version, release, architecture and install date; `-ql` lists files, including build-id links that are normal on RHEL; `-qf` resolves a path back to its NEVRA.

### Verification and history

```bash
rpm -V bc; echo "verify-exit=$?"
dnf -q history | head -4
```

```text
verify-exit=0
ID     | Command line             | Date and time    | Action(s)      | Altered
-------------------------------------------------------------------------------
     2 | -y -q install bc         | 2026-12-13 17:54 | Install        |    1  <
     1 | --config /builddir/resul | 2026-11-13 01:27 | Install        |  137 >E
```

Line by line: `rpm -V` prints nothing and exits 0 when every recorded file matches its checksum, size, mode and owner. Any output line is a difference, coded by position: `S` size, `M` mode, `5` digest, `U` user, `G` group, `T` timestamp. The history shows the image build as transaction 1 and our install as 2, with `<` marking the current position.

## Files and configuration

| Path | Purpose |
|---|---|
| `/etc/yum.repos.d/*.repo` | Repository definitions |
| `/var/lib/rpm/` | RPM database |
| `/var/cache/dnf/` | Cached packages and metadata |
| `/var/log/dnf.log` | Transaction log |
| `dnf history` | Structured transaction history |

## Guided walkthrough

1. See what is available and what is installed.

   ```bash
   dnf -q list installed bc 2>/dev/null; dnf -q info bc | head -4
   ```

2. Install, then inspect the transaction.

   ```bash
   sudo dnf -y install bc; sudo dnf history | head -3
   ```

3. Verify the package and then change a file deliberately.

   ```bash
   rpm -V bc; sudo touch /usr/bin/bc; rpm -V bc
   ```

4. Undo the transaction.

   ```bash
   sudo dnf history undo last
   ```

## Common mistakes

### `dnf remove` removes more than expected

Cause: dependent packages are removed with it.

Fix: read the transaction summary before confirming; use `--noautoremove` or remove the leaf package instead.

### `rpm -V` reports differences in configuration files

Cause: configuration files are expected to change; `%config` files show as modified legitimately.

Fix: read the output position by position and compare with the packaged original.

### Mixing `rpm -i` and `dnf`

Cause: rpm does not resolve dependencies or record history.

Fix: use `dnf install ./file.rpm`; use `rpm -i` only for genuine offline cases.

### Module stream errors

Cause: an installed stream conflicts with the requested package.

Fix: `dnf module list <name>` and `dnf module reset`/`switch-to` deliberately.

## Security notes

- `rpm -V` over the whole system (`rpm -Va`) is a cheap integrity check; unexpected `5` mismatches on binaries are serious.
- GPG checking is on by default; `--nogpgcheck` disables the only authenticity control on a package.
- History tells you what an attacker with package access did and when.
- Module streams can pin an old runtime with known flaws; audit them.

## Who uses this

- System administrators: patching, rollback and integrity checks.
- DevOps engineers: image builds and pinned NEVRAs.
- Network engineers: appliance updates.
- Security practitioners: `rpm -Va` as an integrity baseline.
- Support staff: "which package owns this file" has an exact answer.

## Debian and RHEL differences

| Item | Debian family | RHEL family |
|---|---|---|
| Install | `apt install` | `dnf install` |
| Query owner | `dpkg -S` | `rpm -qf` |
| Verify | `debsums` (separate) | `rpm -V` built in |
| Transaction undo | not built in | `dnf history undo` |

## Exercises

**Beginner.** Show a package's NEVRA, its three first files, and its install date.

**Intermediate.** Verify a package, modify one of its files, verify again, and interpret the output codes.

**Challenge.** An update broke a service and you must roll it back. Write the commands to identify the transaction and undo it, and state what undo cannot restore.

## Knowledge check

1. What does `rpm -qf` answer?
2. What does a silent `rpm -V` mean?
3. What does the `5` in verify output mean?
4. What does `dnf history undo` reverse?
5. Why prefer `dnf install ./file.rpm` to `rpm -i`?

## Summary and further reading

dnf resolves and records; rpm unpacks, identifies and verifies. History gives rollback, and `rpm -V` gives integrity.

- `man 8 dnf`, `man 8 rpm`, `man 5 dnf.conf`
- `man 1 rpm` for query formats

## Navigation

Previous: [apt and dpkg](02-apt-and-dpkg.md)
Next: [Repositories and signing keys](04-repositories-and-signing-keys.md)
Module: [Module 07 overview](README.md)
