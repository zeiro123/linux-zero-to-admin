---
title: Terminal, console, TTY and shell
module: 01
lesson: 06
difficulty: beginner
time: 25 minutes
prerequisites: [01-03]
---

# Terminal, console, TTY and shell

| | |
|---|---|
| Difficulty | Beginner |
| Estimated time | 25 minutes |
| Prerequisites | Lesson 01.03 |

## What you will be able to do

- Tell apart the console, a virtual terminal, a pseudo-terminal, a terminal emulator and a shell.
- Explain why a command behaves differently when it has no terminal.
- Find the terminal device your session is attached to.
- Recognise the classic "not a tty" failure and fix it.

## Why it matters

A cron job runs a script that works perfectly by hand and fails every night. The script calls a program that asks for confirmation, or prints colour codes into a log, or reads from standard input. The program is not broken; it has no terminal, and the script never accounted for that.

The same distinction explains why `sudo` can ask for a password from a terminal even when its output is redirected, and why some commands refuse to run under a pipe.

## In plain language

The console is the keyboard and screen physically attached to the machine. A terminal is anything that behaves like one. A shell is the program that reads your commands and runs them.

Think of a phone call: the terminal is the handset, the shell is the person you are talking to, and the console is the phone in the lobby that anyone can pick up.

## Technically

The layers, from hardware to prompt:

| Layer | What it is | Device |
|---|---|---|
| Console | The kernel's own terminal, attached to the physical or virtual screen | `/dev/console` |
| Virtual terminal | One of the text sessions on the local screen, switched with Ctrl-Alt-F1 to F6 | `/dev/tty1` to `/dev/tty6` |
| Pseudo-terminal | A software terminal pair created by SSH, tmux or a terminal emulator | `/dev/pts/N` |
| Terminal emulator | A graphical program that provides a pseudo-terminal | a window, not a device |
| Shell | The program that reads commands and executes them | a process, not a device |

A **pseudo-terminal** is a pair: a master side, held by the program that created it (SSH daemon, tmux, your terminal emulator), and a slave side, which is the device the shell uses. That is why `tty` inside an SSH session reports `/dev/pts/0` rather than a physical device.

`/dev/tty` is special: it always refers to the controlling terminal of the current process, whichever one that is. `/dev/ptmx` is the multiplexer used to allocate new pseudo-terminals.

Whether a process has a terminal matters because of three behaviours: line editing (the terminal driver handles backspace and Ctrl-C), buffering (output to a terminal is line-buffered, output to a file is block-buffered), and programs that deliberately require a terminal for safety, such as password prompts.

## Diagram

```mermaid
flowchart LR
    KB[Keyboard and screen] --> C[/dev/console/]
    KB --> V[/dev/tty1..6/]
    SSH[SSH client] --> SSHD[sshd]
    SSHD --> PTM[pty master]
    PTM --- PTS[pty slave /dev/pts/N]
    EMU[Terminal emulator] --> PTM2[pty master]
    PTM2 --- PTS2[pty slave]
    PTS --> SH[Shell process]
    PTS2 --> SH2[Shell process]
    C --> SH3[Login shell on console]
```

Every interactive session ends in a shell attached to some terminal device, whether that device is physical or a pseudo-terminal pair.

## Commands

### tty

Purpose: print the terminal device attached to standard input, or say that there is none.

```bash
tty
```

Output from a session started through a pseudo-terminal:

```text
/dev/pts/2
```

Line by line: `/dev/pts/2` is the slave side of a pseudo-terminal, the third one allocated in this session. Run the same command in a cron job or a pipeline and it prints `not a tty`, which is not an error but a fact your script must handle.

### ls -l on the terminal devices

Purpose: see the device nodes and their permissions.

```bash
ls -l /dev/tty /dev/console /dev/ptmx
```

```text
crw------- 1 root root 5, 1 Dec 12 20:03 /dev/console
crw-rw-rw- 1 root tty  5, 2 Dec 12 20:03 /dev/ptmx
crw-rw-rw- 1 root tty  5, 0 Dec 12 20:03 /dev/tty
```

Line by line: `c` means character device. The two numbers are the major and minor device numbers the kernel uses to route the device, not sizes. `/dev/console` is `600 root:root`, usable only by root. `/dev/tty` and `/dev/ptmx` are `666`, world-usable by design, because any user needs to open their own terminal; the kernel still restricts what each process can do with it.

### stty

Purpose: show and change terminal driver settings: the keys for interrupt and end of file, the window size, echo, and line discipline.

```bash
stty -a
```

Output from a pseudo-terminal, first two lines:

```text
speed 38400 baud; rows 0; columns 0; line = 0;
intr = ^C; quit = ^\; erase = ^?; kill = ^U; eof = ^D; eol = <undef>;
```

Line by line: `speed 38400` is a legacy default that no longer reflects the actual link. `rows 0; columns 0` means the terminal has not told the kernel its size, which is why `top` may draw badly. `intr = ^C` is why Ctrl-C interrupts, `eof = ^D` is why Ctrl-D ends input to a program like `cat`. These are terminal driver settings, not shell settings: `stty` changes the driver, which is why it needs a terminal.

### ps -p 1 -o comm=

Purpose: show what PID 1 is, which tells you which init system owns the console.

```bash
ps -p 1 -o comm=
```

```text
systemd
```

`systemd` spawns the getty processes that present login prompts on the virtual terminals. If PID 1 were a shell or an application, as in a container, there would be no virtual terminals and no login on the console.

## Files and configuration

| Path | Purpose |
|---|---|
| `/dev/tty` | The current process's controlling terminal |
| `/dev/console` | Kernel console, receives kernel messages |
| `/dev/pts/` | Pseudo-terminal slaves, one per session |
| `/dev/ptmx` | Pseudo-terminal multiplexer |
| `/etc/default/console-setup` | Console keyboard and font on Debian-family systems |
| `/etc/systemd/logind.conf` | Session and terminal handling for logind |

## Guided walkthrough

1. Find your terminal device.

   ```bash
   tty
   ```

2. Prove that a pipeline has no terminal.

   ```bash
   tty | cat
   ```

   Expect `not a tty`.

3. See what a program sees when it starts without one.

   ```bash
   echo hello | cat -A
   ```

4. Allocate a pseudo-terminal explicitly to observe the difference.

   ```bash
   script -qec 'tty; stty size' /dev/null
   ```

   `script` creates a pty for the command it runs, which is why `tty` now answers with a device path. This is also how you record a session.

5. Check PID 1 and list the terminals that exist.

   ```bash
   ps -p 1 -o comm=
   ls /dev/pts
   ```

6. Read the terminal settings and identify the interrupt and end-of-file keys.

   ```bash
   stty -a | head -2
   ```

## Common mistakes

### `not a tty` in a script

Cause: the script calls `tty` or a program that requires a terminal, from cron, a pipeline or a service.

Fix: test first (`[ -t 0 ]`), and use a program's non-interactive mode where one exists. Do not allocate a pty just to hide the message.

### `sudo` asks for a password and there is nowhere to type it

Cause: `sudo` reads the password from the terminal, and the command runs without one.

Fix: use `sudo -n` to fail instead of prompting, or run the command from a terminal. For automation, use a targeted sudoers rule or a service manager, not a password in a pipe.

### Colour codes in log files

Cause: tools detect a terminal and colourise; redirected output keeps the codes.

Fix: pass the tool's colour option explicitly, for example `--color=never`, or set `TERM=dumb` for the command.

### `top` draws badly over a serial console

Cause: the terminal never reported its size, so `stty size` shows `0 0`.

Fix: set the size (`stty rows 40 columns 100`) or use `top -b` for batch output.

## Security notes

- `/dev/tty` is world-writable by design; that is not a vulnerability, but any program you run can write to your terminal, which is why escape sequences can be used to spoof output.
- Terminal escape sequences in untrusted output can change your prompt or hide text. Use `cat -v` when inspecting suspicious data.
- `script` and similar tools record everything, including passwords typed at prompts. Handle recordings as sensitive.
- SSH allocates a pseudo-terminal by default; `ssh -T` disables it, which is the correct choice for automation.

## Who uses this

- System administrators: cron and service failures are often terminal-related.
- DevOps engineers: CI runners have no terminal, so scripts must be non-interactive by design.
- Network engineers: console servers and serial terminals are the same abstraction.
- Security practitioners: terminal escape sequences are a real social-engineering vector.
- Support staff: "run it in a terminal" and "paste the output" are different requests.

## Debian and RHEL differences

| Task | Debian family | RHEL family |
|---|---|---|
| Console keyboard | `dpkg-reconfigure keyboard-configuration` | `localectl set-keymap` |
| Virtual terminals | Six by default | Six by default |
| Session tool | `loginctl` | `loginctl` |

## Exercises

**Beginner.** Run `tty` in a terminal, in a pipeline and through `script`. Record all three answers.

**Intermediate.** Find the interrupt, quit and end-of-file characters on your system, and demonstrate each with a harmless command.

**Challenge.** A backup script works by hand and fails from cron with `not a tty`. Write the three checks you would add to find which command needs a terminal, without changing the cron schedule.

## Knowledge check

1. What is the difference between the console and a pseudo-terminal?
2. Why does `/dev/tty` exist when `/dev/pts/N` already names your terminal?
3. What three behaviours change when a process has no terminal?
4. Why is it wrong to allocate a pty just to silence `not a tty`?
5. Which process creates the login prompts on virtual terminals?

## Summary and further reading

The console is the machine's own terminal, a pseudo-terminal is a software pair created by SSH, tmux or a terminal emulator, and the shell is the program at the end of the chain. Terminal presence changes buffering, line editing and whether a program will prompt at all.

- tty(1) and tty_ioctl(4) manual pages
- `man 7 pty` for pseudo-terminal behaviour
- script(1) manual page for session recording

## Navigation

Previous: [Open-source licences](05-open-source-licences.md)
Next: [bash, zsh and sh](07-bash-zsh-and-sh.md)
Module: [Module 01 overview](README.md)
