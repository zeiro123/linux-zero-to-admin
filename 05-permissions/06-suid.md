---
title: SUID
module: 05
lesson: 06
difficulty: intermediate
time: 25 minutes
prerequisites: [05-05]
---

# SUID

| | |
|---|---|
| Difficulty | Intermediate |
| Estimated time | 25 minutes |
| Prerequisites | Lesson 05.05 |

## What you will be able to do

- Explain what the set-user-ID bit does at execution time.
- Find every SUID binary and justify each one.
- Explain why SUID on a script is ignored by Linux.
- Recognise the SUID binaries that are worth worrying about.

## Why it matters

SUID is how an unprivileged user can change their own password. The program `/usr/bin/passwd` runs with root's effective UID, but only does the one thing it was written to do. Every SUID binary is a small privileged program, and every one is a potential escalation if it has a flaw.

An audit that cannot list and justify SUID binaries has not answered the privilege question.

## In plain language

Normally a program runs with your identity. With SUID set, it runs with the file owner's identity for the duration.

That is how `passwd` can write to `/etc/shadow`, which you cannot write to yourself.

## Technically

At `execve`, if the file's set-user-ID bit is set, the process's effective UID becomes the file owner's UID (and the saved UID is set, so it can drop and regain). The real UID stays yours, which is why `passwd` knows who is asking.

The bit appears as `s` in the owner's execute position: `-rwsr-xr-x`, or `S` when execute is not set, which disables the effect.

Linux ignores SUID on interpreted scripts, because the kernel would run the interpreter rather than the script. That closes an obvious hole and is why `sudo` exists.

## Diagram

```mermaid
flowchart LR
    U[alice runs passwd] --> E[execve with SUID]
    E --> R[real uid 2001, effective uid 0]
    R --> W[may write /etc/shadow]
    W --> D[program drops privilege after the write]
```

The effective UID is elevated only while the program runs.

## Commands

### Seeing it

```bash
ls -l /usr/bin/passwd
```

```text
-rwsr-xr-x 1 root root 93640 Feb  2  2026 /usr/bin/passwd
```

Line by line: the `s` in place of the owner's `x` is the SUID bit. The file is owned by root, so any user who runs it gains root's effective UID inside the program.

### Finding them

```bash
find /usr/bin -xdev -perm -4000 -type f
```

```text
/usr/bin/umount
/usr/bin/chfn
/usr/bin/gpasswd
/usr/bin/chsh
/usr/bin/passwd
```

Line by line: `-perm -4000` means "at least the SUID bit"; `-type f` excludes directories; `-xdev` keeps the search on one filesystem. Each of these is a setuid-root program shipped by the distribution, and each should be on a known list.

## Files and configuration

| Path | Purpose |
|---|---|
| `/usr/bin/passwd` | Change your own password |
| `/usr/bin/su` | Switch user, setuid-root on some systems |
| `/usr/bin/sudo` | Run commands as another user |
| `/usr/bin/mount`, `/usr/bin/umount` | Mounting on some distributions |
| mount option `nosuid` | Ignore SUID bits on that filesystem |

## Guided walkthrough

1. Inspect a known SUID binary.

   ```bash
   ls -l /usr/bin/passwd /usr/bin/sudo 2>/dev/null
   ```

2. List every SUID file on the system, read-only.

   ```bash
   sudo find / -xdev -perm -4000 -type f 2>/dev/null
   ```

3. Show the bit in octal.

   ```bash
   stat -c '%A %a %n' /usr/bin/passwd
   ```

4. Create a SUID copy of a harmless binary and observe that it works only for root-owned files.

   ```bash
   cp /usr/bin/id /tmp/id-suid; sudo chown root:root /tmp/id-suid; sudo chmod 4755 /tmp/id-suid
   /tmp/id-suid
   ```

## Common mistakes

### A SUID script does nothing

Cause: Linux ignores the bit on scripts.

Fix: use a compiled helper or `sudo` with a narrow rule; never work around it by making the interpreter SUID.

### SUID stopped working after an update

Cause: the package replaced the binary, or `chown` cleared the bits.

Fix: check with `ls -l`; reinstall the package rather than re-applying bits by hand.

### A filesystem mounted `nosuid` breaks a tool

Cause: the binary lives on a filesystem where SUID is ignored, common for `/home` and `/tmp`.

Fix: keep privileged binaries on a normal system filesystem.

## Security notes

- Every SUID binary is a privileged program; vulnerabilities in them are local root.
- `nosuid` on `/tmp`, `/home` and removable media is standard hardening.
- An unexpected SUID binary in `/tmp` or `/home` is a serious finding: it cannot work from a `nosuid` mount, but it may work elsewhere.
- `find / -perm -4000 -newer <date>` finds recently added ones, a useful compromise check.

## Who uses this

- System administrators: audit and justify the SUID list.
- DevOps engineers: containers rarely need SUID; disable where possible.
- Network engineers: appliances ship their own set.
- Security practitioners: SUID binaries are a standard local escalation target.
- Support staff: "a copy of this program will not run" is often a `nosuid` mount.

## Debian and RHEL differences

| Item | Debian family | RHEL family |
|---|---|---|
| `su` SUID | setuid root | setuid root |
| `mount` SUID | usually not | often setuid root |
| Default `nosuid` mounts | `/tmp` sometimes | `/home` often |

## Exercises

**Beginner.** List the SUID binaries under `/usr/bin` and state what each does.

**Intermediate.** Show that a SUID copy of `id` reports root while a normal copy reports your user.

**Challenge.** An auditor asks you to justify every SUID binary on a server. Write the review method, the evidence you would keep, and the rule you would apply to a new one.

## Knowledge check

1. What does SUID change at execution?
2. Why does `passwd` need it?
3. Why are SUID scripts ignored?
4. What does `nosuid` do?
5. Why does `ls` show `S` instead of `s` sometimes?

## Summary and further reading

SUID runs a program with the file owner's effective UID. It is necessary for a few tools, dangerous in general, ignored on scripts, and disabled by `nosuid`. Keep a list and check it.

- `man 2 execve`, `man 1 chmod`, `man 7 capabilities`
- `man 5 fstab` for `nosuid`

## Navigation

Previous: [umask and default permissions](05-umask-and-default-permissions.md)
Next: [SGID and directory inheritance](07-sgid-and-directory-inheritance.md)
Module: [Module 05 overview](README.md)
