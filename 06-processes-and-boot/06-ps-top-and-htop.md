---
title: ps, top and htop
module: 06
lesson: 06
difficulty: beginner
time: 25 minutes
prerequisites: [06-05]
---

# ps, top and htop

| | |
|---|---|
| Difficulty | Beginner |
| Estimated time | 25 minutes |
| Prerequisites | Lesson 06.05 |

## What you will be able to do

- Choose the right `ps` invocation for a question.
- Read load average and CPU percentages without misinterpreting them.
- Use `top` in batch mode for a snapshot and interactively for triage.
- Decide when `htop` or `atop` is worth installing.

## Why it matters

"CPU at 100%" and "load average 40" are not the same statement, and neither is automatically a problem. Reading these tools correctly is what stops you killing the wrong process during an incident.

## In plain language

`ps` answers "what is running now" in a single snapshot. `top` refreshes that snapshot and adds system-wide totals. `htop` is a friendlier `top`.

## Technically

`ps aux` uses BSD syntax: user, PID, CPU, memory, virtual size, resident size, TTY, state, start time, CPU time, command. `ps -ef` uses System V syntax: UID, PID, PPID, C, STIME, TTY, TIME, CMD.

Load average counts processes in runnable and uninterruptible states, averaged over 1, 5 and 15 minutes. It is not a percentage of CPU; on a machine with 8 CPUs, a load of 8 means fully busy but not necessarily slow.

## Diagram

```mermaid
flowchart LR
    Q[Question] --> S{Snapshot or live?}
    S -->|snapshot| P[ps]
    S -->|live| T[top or htop]
    P --> A[Who and what]
    T --> B[How much]
```

`ps` for facts, `top` for rates.

## Commands

### Snapshot

```bash
ps aux | head -4
```

```text
USER         PID %CPU %MEM    VSZ   RSS TTY      STAT START   TIME COMMAND
root           1 22.7  0.1  24216 15460 ?        Ss   19:10   0:00 /sbin/init
root           2  0.0  0.0   3820  2524 ?        Sl   19:10   0:00 /init
root           3  0.0  0.0   3680  2220 ?        S    19:10   0:00 init-watcher
```

Line by line: `%CPU` here is the average over the process lifetime, not an instant; a process that used a full core for a second and has run for an hour shows a fraction. `VSZ` is address space, `RSS` is resident memory in kilobytes. `TIME` is cumulative CPU time.

### Live

```bash
top -b -n1 | head -8
```

```text
top - 19:10:33 up  3:21,  1 user,  load average: 0.83, 0.41, 0.54
Tasks:  88 total,   2 running,  86 sleeping,   0 stopped,   0 zombie
%Cpu(s):  4.4 us,  0.0 sy,  0.0 ni, 95.6 id,  0.0 wa,  0.0 hi,  0.0 si,  0.0 st
MiB Mem :   7669.4 total,   5574.2 free,   1083.7 used,   1201.7 buff/cache
MiB Swap:   2048.0 total,   2048.0 free,      0.0 used.   6585.7 avail Mem
```

Line by line: the load averages are 0.83, 0.41 and 0.54: short-term busier than long-term. `%Cpu(s)` splits user, system, nice, idle, I/O wait (`wa`), hardware and software interrupts, and steal (`st`, time the hypervisor took). `avail Mem` is the number to watch, not `free`.

### Forest

```bash
ps -ef --forest | head -6
```

Line by line: same data with parent-child indentation, which answers "what started this".

## Files and configuration

| Item | Meaning |
|---|---|
| `/proc/loadavg` | Load averages and running/total tasks |
| `/proc/meminfo` | Memory detail |
| `top -b -n1` | Batch snapshot, scriptable |
| `top -p <pid>` | Watch one process |
| `ps -o` | Choose columns |

## Guided walkthrough

1. Take a snapshot and choose columns you need.

   ```bash
   ps -eo pid,ppid,stat,%cpu,%mem,cmd --sort=-%cpu | head -6
   ```

2. Read load average and compare with CPU count.

   ```bash
   nproc; cat /proc/loadavg
   ```

3. Watch one process.

   ```bash
   sleep 300 & top -b -n1 -p $! | tail -4
   ```

4. Check memory pressure rather than free memory.

   ```bash
   awk '/MemAvailable|MemTotal|SwapFree/ {print}' /proc/meminfo
   ```

## Common mistakes

### "Load is 4, the server is dying" on a 16-core host

Cause: load is compared with 1, not with the core count.

Fix: divide by `nproc`; 4 on 16 cores is 25 percent busy.

### `%CPU` misread as instantaneous

Cause: `ps` reports a lifetime average.

Fix: use `top` or sample twice and compare.

### High `wa`

Cause: mistaken for CPU load.

Fix: `wa` is I/O wait; investigate the storage path, not the CPU.

### Killing processes because memory looks full

Cause: `free` reported little free memory because of caches.

Fix: read `available`; caches are reclaimable.

## Security notes

- `top` and `ps` show other users' command lines; secrets passed as arguments are visible to everyone. Pass secrets by file or environment instead.
- `atop` keeps historical process accounting, which is useful after an incident when `ps` is gone.
- A process name can be spoofed; check `/proc/<pid>/exe` and cgroup, not just `comm`.

## Who uses this

- System administrators: daily triage.
- DevOps engineers: container resource checks.
- Network engineers: daemon CPU use on appliances.
- Security practitioners: identifying unexpected processes.
- Support staff: first-line "is it busy".

## Debian and RHEL differences

| Item | Debian family | RHEL family |
|---|---|---|
| `htop` package | `htop` | `htop` in EPEL or base |
| `atop` | `atop` | `atop` |
| `ps` | procps-ng | procps-ng |

## Exercises

**Beginner.** Print the five processes using the most CPU with PID, state and command.

**Intermediate.** Interpret a load average of 3.5 on a 2-core VM and state whether it is overloaded.

**Challenge.** A server shows high `wa` and low `us`. Write the three commands you would run next and what each would tell you.

## Knowledge check

1. What is the difference between `ps aux` and `ps -ef`?
2. What does load average count?
3. What does `wa` mean in `top`?
4. Why is `available` better than `free`?
5. What does `%CPU` in `ps` actually measure?

## Summary and further reading

`ps` snapshots, `top` measures rates. Load average counts runnable and blocked tasks, so divide by the core count, and prefer `available` memory over `free`.

- `man 1 ps`, `man 1 top`, `man 1 free`
- `man 5 proc` for `/proc/loadavg`

## Navigation

Previous: [Processes, threads and states](05-processes-threads-and-states.md)
Next: [Signals and kill](07-signals-and-kill.md)
Module: [Module 06 overview](README.md)
