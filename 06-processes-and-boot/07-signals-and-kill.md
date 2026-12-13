---
title: Signals and kill
module: 06
lesson: 07
difficulty: beginner
time: 25 minutes
prerequisites: [06-06]
---

# Signals and kill

| | |
|---|---|
| Difficulty | Beginner |
| Estimated time | 25 minutes |
| Prerequisites | Lesson 06.06 |

## What you will be able to do

- Name the signals that matter and what each is for.
- Stop a process politely, then forcefully, in that order.
- Explain why `SIGKILL` is a last resort and what it loses.
- Find the signal number to name mapping without guessing.

## Why it matters

`kill -9` is the most overused command in Linux. It skips cleanup, leaves lock files, half-written files and unreleased resources, and it does not work on `D` state processes anyway.

Knowing the difference between `TERM`, `HUP`, `INT` and `KILL` is what turns a restart into a clean restart.

## In plain language

A signal is a short message to a process. Some ask it to stop, some ask it to reload, some cannot be ignored.

`kill` is badly named: it sends a signal, and the default signal is a polite request.

## Technically

| Signal | Number | Meaning | Catchable |
|---|---|---|---|
| SIGHUP | 1 | Hangup; often reload configuration | yes |
| SIGINT | 2 | Interrupt, what Ctrl-C sends | yes |
| SIGQUIT | 3 | Quit with core dump, Ctrl-backslash | yes |
| SIGKILL | 9 | Immediate termination | no |
| SIGTERM | 15 | Polite termination request | yes |
| SIGSTOP | 19 | Pause | no |
| SIGCONT | 18 | Resume | yes |
| SIGUSR1, SIGUSR2 | 10, 12 | Application defined | yes |

`SIGTERM` is the default and lets the program clean up. `SIGKILL` is handled by the kernel: the process is removed without running any handler, so it cannot flush buffers or remove sockets.

## Diagram

```mermaid
flowchart LR
    K[kill PID] --> T[SIGTERM]
    T --> H{handler runs?}
    H -->|cleans up| X[Exits]
    H -->|ignores or hangs| N[Escalate]
    N --> K9[SIGKILL by kernel]
```

Polite first, forceful second.

## Commands

### The list

```bash
kill -l | head -3
```

```text
 1) SIGHUP\t 2) SIGINT\t 3) SIGQUIT\t 4) SIGILL\t 5) SIGTRAP
 6) SIGABRT\t 7) SIGBUS\t 8) SIGFPE\t 9) SIGKILL\t10) SIGUSR1
11) SIGSEGV\t12) SIGUSR2\t13) SIGPIPE\t14) SIGALRM\t15) SIGTERM
```

Line by line: `kill -l` prints numbers and names. This is the authoritative mapping on your system; do not rely on memory for the less common ones.

### A polite stop

```bash
sleep 300 &
pid=$!
ps -o pid,stat,ni,cmd -p "$pid"
kill -TERM "$pid"
sleep 1
ps -p "$pid" >/dev/null 2>&1 && echo "still running" || echo "terminated by SIGTERM"
```

```text
    PID STAT  NI CMD
    496 R      0 sleep 300
terminated by SIGTERM
```

Line by line: the process is listed, `SIGTERM` is sent, and after a second it is gone. `sleep` has no cleanup to do, so either signal would work; a database would not be so forgiving.

### By name

```bash
pgrep -a sleep | head -3
pkill -TERM -x sleep
```

Line by line: `pgrep -a` shows the PID and full command so you can confirm what you are about to hit; `pkill -x` matches the exact process name, which is safer than a substring.

## Files and configuration

| Item | Meaning |
|---|---|
| `kill -l` | List signals |
| `kill -s NAME PID` | Long form |
| `kill -0 PID` | Test existence without sending |
| `pkill -f` | Match the full command line, risky |
| `systemctl kill` | Send a signal to a unit's cgroup |

## Guided walkthrough

1. Start two processes and send different signals.

   ```bash
   sleep 200 & a=$!; sleep 200 & b=$!
   kill -HUP $a; kill -TERM $b; sleep 1; ps -o pid,stat,cmd -p $a,$b
   ```

2. Show that `-0` tests existence.

   ```bash
   kill -0 $$ && echo "shell exists"
   ```

3. Confirm a name before killing by pattern.

   ```bash
   pgrep -a -f 'sleep 200'
   ```

4. Reload instead of restart, where supported.

   ```bash
   systemctl reload ssh 2>/dev/null || echo "unit does not support reload here"
   ```

## Common mistakes

### `kill -9` as the first attempt

Cause: it always works when the process is killable.

Fix: `SIGTERM`, wait, then `SIGKILL`; give the service time to flush and remove its socket.

### Killing a `D` state process

Cause: it appears hung.

Fix: signals are delivered on return from the blocking syscall; fix the I/O. `SIGKILL` cannot interrupt kernel-blocking waits.

### `pkill -f` killed the wrong thing

Cause: the pattern matched the shell running the command, or an unrelated process.

Fix: `pgrep -a` first, then use PIDs.

### Service restarts leave a stale PID or socket

Cause: `SIGKILL` skipped cleanup.

Fix: restart through `systemctl restart`, which uses the unit's `KillSignal=` and `TimeoutStopSec=`.

## Security notes

- `kill` is limited to your own processes and, for root, everything; there is no cross-user signalling otherwise.
- Sending `SIGHUP` to a service is a configuration reload in the best case and a crash in the worst; check the unit.
- Repeated killing of a supervised service produces restart loops, which can hide the real fault and consume resources.
- `SIGSTOP` on a critical service is a denial of service and leaves no log entry in the application.

## Who uses this

- System administrators: restarting and reloading services.
- DevOps engineers: container stop signals and grace periods.
- Network engineers: daemon reloads on appliances.
- Security practitioners: understanding what a stopped process implies.
- Support staff: "I used kill -9 and now it will not start" is this lesson.

## Debian and RHEL differences

| Item | Debian family | RHEL family |
|---|---|---|
| `kill` built-in versus binary | both exist | both exist |
| systemd `KillSignal` default | SIGTERM | SIGTERM |
| `pkill` | procps-ng | procps-ng |

## Exercises

**Beginner.** List the first ten signals with numbers and names.

**Intermediate.** Start a process, send `SIGTERM`, prove it exited, and explain what a database would have done differently.

**Challenge.** A service ignores `SIGTERM` and takes 90 seconds to stop. Write the unit settings you would change, and explain the risk of setting the timeout too low.

## Knowledge check

1. What is the default signal for `kill`?
2. Which signal cannot be caught?
3. What does `SIGHUP` commonly mean for a service?
4. Why is `SIGKILL` a last resort?
5. What does `kill -0` do?

## Summary and further reading

Signals are messages; `SIGTERM` asks, `SIGKILL` forces. Try polite first, confirm the target with `pgrep -a`, and let systemd handle the escalation with its timeouts.

- `man 7 signal`, `man 1 kill`, `man 1 pkill`
- `man 5 systemd.kill`

## Navigation

Previous: [ps, top and htop](06-ps-top-and-htop.md)
Next: [Jobs and terminal control](08-jobs-and-terminal-control.md)
Module: [Module 06 overview](README.md)
