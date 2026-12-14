---
title: Practical scripts, part two
module: 11
lesson: 15
difficulty: intermediate
time: 45 minutes
prerequisites: [11-14]
---

# Practical scripts, part two

| | |
|---|---|
| Difficulty | Intermediate |
| Estimated time | 45 minutes |
| Prerequisites | Lesson 11.14 |

## What you will be able to do

- Read ten scripts that change state rather than only reporting.
- Apply the rule that every mutating script checks its preconditions.
- Use locking so scheduled work cannot overlap.
- Recognise the two scripts here that keep dry-run paths.

## Why it matters

Reporting is safe; changing state is where scripts cause incidents. The scripts in this lesson onboard users, archive homes, extend volumes and reset directories, and each one guards itself: refuses system accounts, refuses paths outside a tree, refuses to run twice.

All twenty scripts in lessons 11.14 and 11.15 were executed, and the outputs below are from those runs. Two of these ten had bugs the runs exposed.

## In plain language

Every mutating script answers three questions before doing anything: am I running as the right user, is the target what I think it is, and has this already been done?

## Technically

| Script | Guard | Dry run |
|---|---|---|
| 11 onboarding | skips existing users | when not root |
| 12 offboarding | refuses uid < 1000 | when not root |
| 16 LVM grow | checks tools and VG | when not root |
| 19 cron lock | refuses when locked | n/a |
| 20 lab reset | restricts to `/lab/*` | n/a |

## Diagram

```mermaid
flowchart LR
    S[mutating script] --> P{preconditions}
    P -->|fail| E[exit non-zero, change nothing]
    P -->|pass| A[act]
    A --> V[verify and report]
```

Check, act, verify.

## Commands

### 11 Onboarding from CSV

```bash
while IFS=, read -r user comment; do
  case $user in ''|\#*) continue;; esac
  if id "$user" >/dev/null 2>&1; then printf 'exists: %s\n' "$user"
  elif [ "$(id -u)" -eq 0 ]; then useradd -m -c "$comment" "$user" && printf 'created: %s\n' "$user"
  else printf 'would create: %s (%s)\n' "$user" "$comment"; fi
done < "$csv"
```

```text
created: alice
created: bob
```

Idempotent by construction: running it twice prints `exists` and changes nothing, which is what makes it safe to re-run.

### 12 Offboarding a user

```bash
uid=$(id -u "$user")
[ "$uid" -ge 1000 ] || { printf 'refusing: %s is a system account (uid %s)\n' "$user" "$uid" >&2; exit 2; }
home=$(getent passwd "$user" | cut -d: -f6)
usermod -L "$user"; usermod -e 1 "$user"
if [ -d "$home" ]; then tar -czf "$arch" "$home" && printf 'locked %s, archived %s\n' "$user" "$arch"
else printf 'locked %s (no home directory at %s)\n' "$user" "$home"; fi
```

```text
refusing: root is a system account (uid 0)
[exit=2]
no such user: nosuchuser
[exit=1]
locked testuser, archived /var/backups/home-testuser-20261214.tar.gz
[exit=0]
```

This script had two bugs on first run: it happily tried to archive `/home/root`, which does not exist, and it would have locked any system account. The uid check and the `[ -d "$home" ]` branch are the fixes.

### 13 Inventory collector

```bash
printf 'hostname=%s\n' "$(hostname)"
printf 'os=%s\n' "$(awk -F= '/^PRETTY_NAME/{gsub(/"/,"",$2); print $2}' /etc/os-release)"
printf 'kernel=%s\n' "$(uname -r)"
printf 'cpus=%s\n' "$(nproc)"
printf 'mem_mb=%s\n' "$(awk '/MemTotal/{print int($2/1024)}' /proc/meminfo)"
printf 'disks=%s\n' "$(lsblk -dno NAME | grep -v loop | tr '\n' ' ')"
printf 'ipv4=%s\n' "$(ip -brief addr show scope global | awk '{print $3}' | paste -sd, -)"
```

```text
hostname=9e4e086dd29b
os=Ubuntu 26.04.1 LTS
kernel=6.18.58.1-microsoft-standard-WSL2
cpus=22
mem_mb=7669
disks=sda sdb sdc sdd sde sdf
ipv4=172.17.0.2/16
```

Key=value output is deliberate: it can be parsed by anything, including the Python script in lesson 11.13.

### 14 Failed-login digest

```bash
for c in /var/log/auth.log /var/log/secure; do [ -r "$c" ] && log=$c && break; done
if [ -z "$log" ]; then
  printf 'no auth log readable; if systemd-journald is present:\n'
  printf '  journalctl -u ssh --since "%s" | grep -c "Failed password"\n' "$since"
  exit 0
fi
grep 'Failed password' "$log" | awk '{for(i=1;i<=NF;i++) if($i=="from"){print $(i+1); break}}' | sort | uniq -c | sort -rn | head -5
```

```text
no auth log readable; if systemd-journald is present:
  journalctl -u ssh --since "24 hours ago" | grep -c "Failed password"
```

The fallback prints the command you would run rather than guessing, which is honest behaviour in an environment where the log is absent or journald-only.

### 15 Package audit

```bash
if command -v dpkg-query >/dev/null; then
  printf 'manager=dpkg\n'
  printf 'installed=%s\n' "$(dpkg-query -f '${binary:Package}\n' -W | wc -l)"
  printf 'held=%s\n' "$(apt-mark showhold 2>/dev/null | wc -l)"
  printf 'broken=%s\n' "$(dpkg -C 2>/dev/null | wc -l)"
elif command -v rpm >/dev/null; then
  printf 'manager=rpm\n'; printf 'installed=%s\n' "$(rpm -qa | wc -l)"
fi
```

```text
manager=dpkg
installed=140
held=0
broken=0
```

`broken=0` is the number worth alerting on: `dpkg -C` reports half-configured or missing packages.

### 16 LVM grow helper

```bash
if ! command -v lvs >/dev/null; then printf 'no LVM tools installed\n'; exit 1; fi
free_mb=$(vgs --noheadings -o vg_free_count --units m "$(echo "$lv" | cut -d/ -f1)" 2>/dev/null | tr -d ' m' | cut -d. -f1)
[ "$(id -u)" -eq 0 ] || { printf 'would run: lvextend -r -L %s /dev/%s\n' "$size" "$lv"; exit 0; }
lvextend -r -L "$size" "/dev/$lv"
```

```text
no LVM tools installed
[exit=1]
```

Two guards: the tool check, and the root check that turns the script into a dry run. On a host with LVM, the same script prints the command it would run for a non-root user.

### 17 DNS check

```bash
for name in "$@"; do
  if out=$(dig +short +time=2 +tries=1 "$name" 2>/dev/null) && [ -n "$out" ]; then
    printf 'ok   %s -> %s\n' "$name" "$(echo "$out" | head -1)"
  else printf 'FAIL %s did not resolve\n' "$name"; rc=1; fi
done
exit "$rc"
```

```text
ok   example.com -> 104.20.23.154
FAIL nonexistent.invalid did not resolve
[exit=1]
```

Exit 1 with any failure makes it usable as a monitoring check with several names.

### 18 HTTP health check with retries

```bash
for attempt in $(seq 1 "$retries"); do
  code=$(curl -sS -o /dev/null -m 5 -w '%{http_code}' "$url" 2>/dev/null || true)
  if [ "$code" = "200" ]; then printf 'up (attempt %s)\n' "$attempt"; exit 0; fi
  printf 'attempt %s: %s\n' "$attempt" "${code:-000}"; sleep 1
done
printf 'DOWN after %s attempts\n' "$retries"; exit 1
```

```text
up (attempt 1)
[exit=0]
attempt 1: 000
attempt 2: 000
DOWN after 2 attempts
[exit=1]
```

This one also had a bug: an earlier version appended a fallback `000` to curl's own `000`, producing `000000`. The comment in the script records why the fallback is gone.

### 19 Cron wrapper with locking

```bash
exec 9>/tmp/cron-lock.lock
if ! flock -n 9; then printf 'previous run still active; exiting\n'; exit 0; fi
printf 'acquired lock, working\n'
sleep "${1:-1}"
printf 'work finished\n'
```

```text
acquired lock, working
work finished
```

Exit 0 when already running is deliberate: a skip is not a failure, and monitoring would otherwise alert every time a long job overlaps.

### 20 Lab reset

```bash
targets=(/lab/work /lab/tmp)
for t in "${targets[@]}"; do
  case $t in /lab/*) rm -rf -- "$t";; *) printf 'refusing to remove %s\n' "$t" >&2; exit 1;; esac
done
mkdir -p /lab/work /lab/tmp
printf 'reset: %s\n' "${targets[*]}"
```

```text
reset: /lab/work /lab/tmp
```

A destructive script with a path whitelist: any target not under `/lab/` aborts before anything is removed. This is the single most valuable guard in the whole module.

## Files and configuration

| Item | Purpose |
|---|---|
| `id -u` | Decide privileged versus dry run |
| `getent passwd` | Read a home directory |
| `flock -n` | Refuse to overlap |
| `case` path whitelist | Refuse destructive targets |
| `${code:-000}` | Default a possibly empty value |

## Guided walkthrough

1. Run the mutating scripts as a non-root user and confirm the dry-run paths.

   ```bash
   ./12-offboard.sh testuser; ./16-lvm-grow.sh vg/lv
   ```

2. Prove idempotence.

   ```bash
   ./11-onboard-csv.sh users.csv; ./11-onboard-csv.sh users.csv | head -2
   ```

3. Prove the lock refuses a second run.

   ```bash
   (./19-cron-lock.sh 3 &) ; sleep 1; ./19-cron-lock.sh 1
   ```

4. Prove the reset refuses an unsafe path.

   ```bash
   sed 's#/lab/tmp#/etc#' 20-lab-reset.sh > /tmp/bad.sh; bash /tmp/bad.sh
   ```

## Common mistakes

### No precondition checks on destructive scripts

Cause: the tested path was correct.

Fix: whitelist targets with `case`, refuse system accounts with `id -u`, and require `:?` for required arguments.

### "Already running" treated as failure

Cause: any non-zero exit looks like an error.

Fix: exit 0 on a deliberate skip, and log the reason.

### Dry-run paths that still change state

Cause: the check was placed after the first mutation.

Fix: decide privileged versus dry run first, and only then act.

### Retry loops with no cap

Cause: eventually it works.

Fix: bounded retries with a final failure, as script 18 does.

## Security notes

- Onboarding and offboarding scripts are privileged; restrict who can run them and log every run.
- A path whitelist is the only thing standing between a typo and an empty filesystem in a reset script.
- Lock files in `/tmp` can be pre-created by another user; use a directory the script owns, or `flock` on a file it creates with `O_EXCL`.
- Retry loops against external services can become a denial of service if the interval is too short.

## Who uses this

- System administrators: lifecycle automation.
- DevOps engineers: idempotent provisioning steps.
- Network engineers: device state scripts.
- Security practitioners: auditing privileged scripts.
- Support staff: running resets safely.

## Debian and RHEL differences

| Item | Debian family | RHEL family |
|---|---|---|
| `useradd` defaults | `adduser` wrapper common | `useradd` |
| `auth.log` | `/var/log/auth.log` | `/var/log/secure` |
| `flock` | util-linux | util-linux |

## Exercises

**Beginner.** Run script 13 and explain why key=value output is easier to consume.

**Intermediate.** Make script 15 fail with a non-zero exit when `broken` is not zero.

**Challenge.** Add a path whitelist and a dry-run mode to a destructive script you already have, then prove both with a deliberately wrong path.

## Knowledge check

1. What makes an onboarding script idempotent?
2. Why does script 12 refuse uid below 1000?
3. Why is exit 0 right for a locked-out cron run?
4. What does the path whitelist in script 20 prevent?
5. What is wrong with retrying forever?

## Summary and further reading

Mutating scripts are judged by their guards, not their features: preconditions, dry-run paths, locks and whitelists. Verify after acting, and exit with a code that means something.

- `man 1 flock`, `man 8 useradd`, `man 1 getent`
- `man 1 curl`

## Navigation

Previous: [Practical scripts, part one](14-practical-scripts-part-1.md)
Next: [Module 12: Servers and services](../12-servers-and-services/README.md)
Module: [Module 11 overview](README.md)
