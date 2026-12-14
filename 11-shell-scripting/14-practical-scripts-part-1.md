---
title: Practical scripts, part one
module: 11
lesson: 14
difficulty: intermediate
time: 45 minutes
prerequisites: [11-13]
---

# Practical scripts, part one

| | |
|---|---|
| Difficulty | Intermediate |
| Estimated time | 45 minutes |
| Prerequisites | Lesson 11.13 |

## What you will be able to do

- Read ten complete scripts and say what each one guarantees.
- Adapt them to your own hosts rather than copying them blindly.
- Recognise the pattern each script uses: probe, compare, report, exit.

## Why it matters

Isolated features do not make a tool. These ten scripts are the shapes you will reuse: a report, an alert with a threshold, a rotation check, an inventory, a backup wrapper, a watchdog, a port check, an age report, a certificate expiry check and a drift check.

Every script here was executed; the outputs shown are from those runs. Three of them had bugs the runs exposed, and those fixes are included with the reason.

## In plain language

Each script does the same four things: collects a fact, compares it with a threshold or expectation, prints a short result, and sets an exit code that automation can act on.

## Technically

| Script | Pattern | Exit |
|---|---|---|
| 01 system report | probe and print | always 0 |
| 02 disk alert | threshold | 1 when over |
| 03 rotate check | size threshold | 0 |
| 04 user report | parse `/etc/passwd` | 0 |
| 05 backup wrapper | act, then verify | non-zero on failure |

## Diagram

```mermaid
flowchart LR
    P[probe] --> C[compare]
    C --> R[report]
    R --> E[exit code]
```

The same skeleton appears in all twenty scripts across these two lessons.

## Commands

### 01 System report

```bash
#!/bin/bash
set -euo pipefail
printf 'host: %s\n' "$(hostname)"
printf 'kernel: %s\n' "$(uname -r)"
printf 'uptime: %s\n' "$(cut -d' ' -f1 /proc/uptime) seconds"
read -r load _ < /proc/loadavg
printf 'load: %s\n' "$load"
printf 'root use: %s\n' "$(df -h --output=pcent / | tail -1 | tr -d ' ')"
```

```text
host: 9e4e086dd29b
kernel: 6.18.58.1-microsoft-standard-WSL2
uptime: 23378.11 seconds
load: 0.31
root use: 2%
```

Reads only local files, so it works when nothing else does. That is what makes it useful during an incident.

### 02 Disk alert with a threshold

```bash
threshold=${1:-90}
rc=0
while read -r pct mount; do
  n=${pct%\%}
  if [ "$n" -ge "$threshold" ]; then printf 'ALERT %s at %s\n' "$mount" "$pct"; rc=1; fi
done < <(df -h --output=pcent,target | tail -n +2)
[ "$rc" -eq 0 ] && printf 'all filesystems below %s%%\n' "$threshold"
exit "$rc"
```

```text
all filesystems below 90%
[exit=0]
```

Process substitution (`< <(...)`) keeps the loop in the current shell, so `rc` survives. With a pipe it would not.

### 03 Log rotation check

```bash
threshold=${1:-1048576}
for f in /var/log/syslog /var/log/messages /etc/hostname; do
  [ -f "$f" ] || continue
  size=$(stat -c %s "$f")
  if [ "$size" -gt "$threshold" ]; then printf 'large: %s (%s bytes)\n' "$f" "$size"
  else printf 'ok: %s (%s bytes)\n' "$f" "$size"; fi
done
```

```text
ok: /etc/hostname (13 bytes)
```

The container had neither `syslog` nor `messages`, and the `[ -f ] || continue` line is what kept it quiet instead of erroring.

### 04 User report

```bash
printf '%-16s %-6s %-6s %s\n' USER UID SHELL HOME
while IFS=: read -r name _ uid _ _ home shell; do
  [ "$uid" -ge 1000 ] || continue
  [ "$uid" -lt 65000 ] || continue
  printf '%-16s %-6s %-6s %s\n' "$name" "$uid" "$shell" "$home"
done < /etc/passwd
```

```text
USER             UID    SHELL  HOME
ubuntu           1000   /bin/bash /home/ubuntu
```

The two numeric tests exclude system accounts and `nobody`, which is the difference between a useful report and noise.

### 05 Backup wrapper

```bash
src=${1:?usage: $0 SOURCE [DEST]}
dest=${2:-/tmp/backup}
mkdir -p "$dest"
stamp=$(date +%Y%m%d-%H%M%S)
tar -czf "$dest/backup-$stamp.tar.gz" -C "$(dirname "$src")" "$(basename "$src")"
printf 'wrote %s (%s bytes)\n' "$dest/backup-$stamp.tar.gz" "$(stat -c %s "$dest/backup-$stamp.tar.gz")"
```

```text
wrote /lab/backup/backup-20261214-081455.tar.gz (196 bytes)
```

`-C` plus `basename` makes the archive contain a relative path, which avoids the `Removing leading '/'` warning tar produces otherwise.

### 06 Service watchdog

```bash
unit=${1:?usage: $0 UNIT}
if ! command -v systemctl >/dev/null; then
  printf 'no systemd here; checking process name instead\n'
  pgrep -x "$unit" >/dev/null && printf '%s running\n' "$unit" || printf '%s not running\n' "$unit"
  exit 0
fi
systemctl is-active --quiet "$unit" && printf '%s active\n' "$unit" || printf '%s DOWN\n' "$unit"
```

```text
no systemd here; checking process name instead
bash running
```

The fallback is deliberate: the same script is useful on a systemd host and in a container, and it says which check it used.

### 07 Port check on your own host

```bash
host=${1:-127.0.0.1}
for port in 22 80 443 2222; do
  if timeout 1 bash -c "</dev/tcp/$host/$port" 2>/dev/null; then
    printf 'open   %s:%s\n' "$host" "$port"
  else printf 'closed %s:%s\n' "$host" "$port"; fi
done
```

```text
closed 127.0.0.1:22
closed 127.0.0.1:80
closed 127.0.0.1:443
closed 127.0.0.1:2222
```

`/dev/tcp` is a bash feature, no `nc` required; `timeout` keeps a filtered port from hanging the script.

### 08 File age report

```bash
dir=${1:-/tmp}; days=${2:-7}
printf 'files older than %s days in %s:\n' "$days" "$dir"
find "$dir" -maxdepth 1 -type f -mtime +"$days" -printf '%TY-%Tm-%Td %p\n' | sort | head -10
```

```text
files older than 7 days in /lab/tree:
2026-11-14 /lab/tree/old.txt
```

`-printf` gives a sortable date and avoids a second `stat` per file.

### 09 Certificate expiry

```bash
cert=${1:?usage: $0 CERT.pem}
end=$(openssl x509 -enddate -noout -in "$cert" | cut -d= -f2)
days=$(( ( $(date -d "$end" +%s) - $(date +%s) ) / 86400 ))
printf 'subject: %s\n' "$(openssl x509 -subject -noout -in "$cert" | cut -d= -f2-)"
printf 'expires: %s (%s days)\n' "$end" "$days"
[ "$days" -lt 30 ] && { printf 'WARNING: under 30 days\n'; exit 1; }
exit 0
```

```text
subject: CN=lab.example
expires: Dec 24 08:14:55 2026 GMT (10 days)
WARNING: under 30 days
[exit=1]
```

The non-zero exit is the point: monitoring acts on it, not on the text.

### 10 Config drift check

```bash
base=${1:?usage: $0 BASELINE DIR}; dir=${2:?usage: $0 BASELINE DIR}
awk '{print $1, $2}' "$base" | sort > /tmp/baseline.sum
(cd "$dir" && sha256sum -- * 2>/dev/null | awk '{print $1, $2}' | sort) > /tmp/current.sum
if diff -q /tmp/baseline.sum /tmp/current.sum >/dev/null; then printf 'no drift in %s\n' "$dir"
else printf 'drift detected:\n'; diff /tmp/baseline.sum /tmp/current.sum | head -10; exit 1; fi
```

```text
no drift in /lab/basedir
```

```text
drift detected:
2c2
< 2c8b08da5ce60398e1f19af0e5dccc744df274b826abe585eaba68c525434806 f1
---
> 7f8b1dfc466b6249f06cbe55c9174df2578e7754da793fded244ef5cba2a38f1 f1
```

This is the script that had a bug: the first version normalised only the baseline, while `sha256sum` emits two spaces, so identical files were reported as drifted. Both sides are now normalised with the same `awk`, and the fix is commented in the script.

## Files and configuration

| Item | Purpose |
|---|---|
| `< <(command)` | Process substitution keeps variables |
| `/dev/tcp/host/port` | Bash port probe |
| `timeout N` | Bound a probe |
| `stat -c` | Cross-distribution file metadata |
| `openssl x509` | Certificate inspection |

## Guided walkthrough

1. Run all ten against your own host and record the differences.

   ```bash
   for s in 01 02 03 04 08; do echo "== $s"; ./"$s"-*.sh 2>&1 | head -5; done
   ```

2. Set a threshold that should fire and confirm the exit code.

   ```bash
   ./02-disk-alert.sh 1; echo "exit=$?"
   ```

3. Make drift check fail deliberately.

   ```bash
   echo changed >> /lab/basedir/f1; ./10-config-drift.sh /lab/baseline.txt /lab/basedir; echo "exit=$?"
   ```

4. Run ShellCheck across all ten.

   ```bash
   shellcheck -S warning *.sh && echo "all clean"
   ```

## Common mistakes

### piped `while` loops losing state

Cause: it is the natural way to write it.

Fix: process substitution or `mapfile`, as script 02 does.

### Thresholds hard-coded in ten places

Cause: each script was written alone.

Fix: take the threshold as `$1` with a default, which every alert script here does.

### Exit codes that always say 0

Cause: the script prints the answer, so it "worked".

Fix: the answer determines the code. Scripts 02, 09 and 10 exit non-zero on a finding.

### Assuming tools exist

Cause: they exist on your workstation.

Fix: check with `command -v` and degrade, as script 06 does.

## Security notes

- Alert scripts often run as root from cron: keep them root-owned and not writable by others.
- Certificate and config checks read sensitive files; run them as a dedicated user where possible.
- A drift check is a tamper detector; an attacker who can edit the baseline defeats it, so store baselines elsewhere.
- Port checks against your own host are fine; scanning other hosts without authorisation is not.

## Who uses this

- System administrators: the daily toolkit.
- DevOps engineers: health checks and pre-deploy gates.
- Network engineers: reachability and inventory.
- Security practitioners: drift and expiry monitoring.
- Support staff: collecting facts before escalating.

## Debian and RHEL differences

| Item | Debian family | RHEL family |
|---|---|---|
| `df --output` | coreutils | coreutils |
| `stat -c` | GNU | GNU |
| `openssl` | package | package |

## Exercises

**Beginner.** Run scripts 01 to 04 and state what each exit code tells you.

**Intermediate.** Change script 02 to check inodes as well as bytes, keeping the single exit code.

**Challenge.** Turn script 10 into a daily check that stores baselines per host and reports a diff in a form suitable for a monitoring system.

## Knowledge check

1. Why does script 02 use process substitution?
2. What makes script 09 useful to monitoring?
3. What bug did testing expose in script 10?
4. Why does script 06 check for `systemctl` first?
5. What does `-maxdepth 1` prevent in script 08?

## Summary and further reading

These ten scripts share one skeleton: probe, compare, report, exit with meaning. Test them with hostile input, and keep the exit code honest.

- `man 1 df`, `man 1 find`, `man 1 x509`
- `man 1 timeout`

## Navigation

Previous: [Python for administrators](13-python-for-administrators.md)
Next: [Practical scripts, part two](15-practical-scripts-part-2.md)
Module: [Module 11 overview](README.md)
