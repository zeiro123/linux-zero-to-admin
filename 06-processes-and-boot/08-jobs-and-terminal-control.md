---
title: Jobs and terminal control
module: 06
lesson: 08
difficulty: beginner
time: 20 minutes
prerequisites: [06-07]
---

# Jobs and terminal control

| | |
|---|---|
| Difficulty | Beginner |
| Estimated time | 20 minutes |
| Prerequisites | Lesson 06.07 |

## What you will be able to do

- Move a running command between foreground and background.
- Explain what happens to a job when the terminal closes.
- Use `nohup`, `setsid` and `disown` for work that must survive.
- Read job numbers, PIDs and the `+` and `-` markers.

## Why it matters

Closing a terminal kills the foreground job with `SIGHUP`, which is how a long-running training job dies at the end of a remote session. Knowing the difference between a background job and a detached process prevents that, and knowing `disown` recovers after the fact.

## In plain language

A job is a command started from your shell. It can be in the foreground (owns the terminal), backgrounded (still attached, but not blocking), or stopped (`Ctrl-Z`).

Jobs belong to the shell, not to the system.

## Technically

Job control is a shell feature built on process groups and the terminal's foreground process group. `Ctrl-C` sends `SIGINT` to the whole foreground process group; `Ctrl-Z` sends `SIGTSTP`, which stops it.

When the terminal disappears, the kernel sends `SIGHUP` to the session leader and its process group. `nohup` makes the process ignore `SIGHUP`; `setsid` puts it in a new session so it is not in that group at all; `disown` removes it from the shell's job table so the shell will not send `SIGHUP` on exit.

## Diagram

```mermaid
flowchart LR
    C[Ctrl-Z] --> S[Job stopped]
    S --> B["bg: continue in background"]
    S --> F["fg: back to foreground"]
    B --> H{terminal closes}
    H -->|attached| K[SIGHUP]
    H -->|nohup or setsid| A[survives]
```

Stopped jobs can go either way; only detached ones survive the terminal.

## Commands

### Jobs in a pty

```bash
sleep 30 & sleep 30 & jobs; kill %1; jobs
```

```text
[1] 539
[2] 540
[1]-  Running                    sleep 30 &
[2]+  Running                    sleep 30 &
[1]-  Running                    sleep 30 &
[2]+  Running                    sleep 30 &
```

Line by line: each background start prints a job number and a PID. `jobs` lists them: `+` marks the current job (the one `fg` and `bg` act on by default), `-` marks the previous. The number in brackets is the job number for `%1`, not the PID.

### Surviving the terminal

```bash
nohup long-task > out.log 2>&1 &
setsid long-task > out.log 2>&1 < /dev/null &
```

Line by line: `nohup` ignores `SIGHUP` and redirects output if stdout is a terminal; `setsid` detaches into a new session. Redirecting stdin from `/dev/null` prevents the process from blocking on input it will never get.

## Files and configuration

| Command | Effect |
|---|---|
| `jobs -l` | Job number, PID and state |
| `bg %1` | Continue job 1 in background |
| `fg %1` | Bring job 1 to foreground |
| `disown %1` | Remove from the job table |
| `Ctrl-Z` | Stop the foreground job |
| `Ctrl-C` | Interrupt it |

## Guided walkthrough

1. Start a foreground job, stop it, background it.

   ```bash
   sleep 300
   # press Ctrl-Z, then:
   bg
   jobs -l
   ```

2. Bring it back and interrupt it.

   ```bash
   fg
   # press Ctrl-C
   ```

3. Start a detached task and confirm it outlives the shell.

   ```bash
   setsid sleep 600 > /dev/null 2>&1 < /dev/null &
   pgrep -a sleep | tail -2
   ```

4. Compare with a plain background job after logging out: the plain one receives `SIGHUP`.

## Common mistakes

### A background job dies on logout

Cause: it was still in the shell's session and received `SIGHUP`.

Fix: `disown`, or start it with `nohup` or `setsid`; for permanent work, write a systemd unit instead.

### `bg` does nothing

Cause: the job was never stopped, or job control is off in a non-interactive shell.

Fix: `Ctrl-Z` first; job control requires an interactive shell with a terminal.

### Output lost when backgrounding

Cause: the process writes to a terminal that is gone, or the buffer is discarded.

Fix: redirect `> file 2>&1` explicitly.

## Security notes

- `setsid` and `nohup` are persistence techniques; a supervisor should notice processes that survive sessions.
- Jobs run with your credentials and cgroup; detached processes still belong to your session's slice.
- Long-lived detached processes bypass systemd supervision, so a crash goes unnoticed until the work is needed.
- Prefer units for anything that must run reliably; they log, restart and are visible.

## Who uses this

- System administrators: maintenance commands that outlive a session.
- DevOps engineers: background builds and log tails.
- Network engineers: long captures on a jump host.
- Security practitioners: session detachment as a persistence mechanism.
- Support staff: "my script stopped when I closed the window" is this lesson.

## Debian and RHEL differences

| Item | Debian family | RHEL family |
|---|---|---|
| Default shell | bash | bash |
| `nohup` | coreutils | coreutils |
| `setsid` | util-linux | util-linux |

## Exercises

**Beginner.** Start two background jobs and identify which is the current one from `jobs`.

**Intermediate.** Show that `disown` keeps a job alive after the shell exits, and that a plain background job does not.

**Challenge.** A colleague's data import died when their SSH session dropped. Write the three ways to prevent it next time, and say which one you would choose for a nightly job and why.

## Knowledge check

1. What does `Ctrl-Z` send?
2. What does `Ctrl-C` send?
3. What is the difference between a job number and a PID?
4. What does `nohup` do?
5. Why prefer a systemd unit to a detached process?

## Summary and further reading

Jobs belong to the shell; the terminal's death kills what is still attached to it. `nohup`, `setsid` and `disown` detach work, and units are the right home for anything that must survive.

- `man 1 bash` (JOB CONTROL), `man 1 nohup`, `man 1 setsid`
- `man 2 setsid`

## Navigation

Previous: [Signals and kill](07-signals-and-kill.md)
Next: [nice and renice](09-nice-and-renice.md)
Module: [Module 06 overview](README.md)
