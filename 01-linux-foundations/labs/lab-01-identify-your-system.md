# Lab 01: Identify your system

| | |
|---|---|
| Module | 01 |
| Time | 30 minutes |
| Environment | Your Ubuntu and Rocky lab machines, or WSL and a container |

## Goal

Produce a one-page inventory of a machine using only commands, and state what each value proves.

## Scenario

You have inherited a server with no documentation. Before you change anything, you must be able to say what it is, what it runs and which release line it belongs to, with evidence for every claim.

## Setup

1. A lab machine from module 00, powered on.
2. A text file for notes: `~/lab/module01-inventory.txt`.

Expected result of setup: the file exists and is empty.

## Tasks

1. Record distribution identity: name, version, codename.
2. Record kernel release, architecture and whether the machine is virtualised.
3. Record package manager and its version.
4. Record the shell, its version, and what `/bin/sh` points to.
5. Record the time zone and the difference between local and UTC time.
6. Record the character encoding the system expects.
7. Add one sentence per line explaining what the value tells you.

## Hints

<details>
<summary>Hint 1</summary>

`/etc/os-release` holds `PRETTY_NAME`, `VERSION_ID` and `VERSION_CODENAME`. `uname -r` and `uname -m` cover the kernel and architecture.

</details>

<details>
<summary>Hint 2</summary>

`systemd-detect-virt` reports the virtualisation; expect `kvm` in a VM, `wsl` in WSL, and a container runtime or the outer VM inside a container.

</details>

<details>
<summary>Hint 3</summary>

`localectl status`, `timedatectl` and `locale charmap` cover the locale and time questions.

</details>

## Verification

```bash
grep -E 'PRETTY_NAME|VERSION_ID' /etc/os-release
uname -r; uname -m
systemd-detect-virt
apt --version 2>/dev/null | head -1 || dnf --version | head -1
ls -l /bin/sh
timedatectl | grep -E 'Time zone|Universal'
locale charmap
```

Expected: each command answers one line of your inventory, and the answers agree with what you wrote. If `systemd-detect-virt` says `none` on a machine you believe is virtual, you are probably on physical hardware.

## Solution

A correct inventory contains: distribution and version from `/etc/os-release`; kernel release and architecture from `uname`; virtualisation from `systemd-detect-virt`; package manager and version; shell (`bash --version | head -1`) and the `/bin/sh` target; time zone and the UTC offset from `timedatectl`; encoding from `locale charmap`. Each line should say what it proves, for example "kernel 6.8.0-45-generic: distribution kernel, patched by apt, not upstream".

## Cleanup

Keep the inventory file; module 02 adds filesystem details to it.
