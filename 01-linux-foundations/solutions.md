# Module 01 solutions

Worked answers, in the order of `exercises.md`.

## Beginner

**1.** Hardware abstraction (drivers, `/dev`, `/sys`), scheduling (scheduler, `ps`), memory (memory manager, `free`), storage (filesystems and VFS, `df`), protection (kernel with uid/gid, capabilities).

**2.** `grep PRETTY_NAME /etc/os-release`, `uname -r`, `uname -m`. The first answers "which distribution and version", the second "which kernel", the third "which architecture".

**3.** `dpkg -S /usr/bin/ls` returned `coreutils-from-uutils` on the lab system; `dpkg -S /usr/bin/awk` returns the alternative selected, typically `mawk` on Ubuntu or `gawk` if installed.

**4.** Ubuntu LTS and Rocky are fixed releases with backporting; the answer is in `/etc/os-release` plus the distribution's release page.

**5.** For example `head -15 /usr/share/doc/bash/copyright`: GPL, copyleft. The obligation is to distribute source under the same licence when you distribute the work.

**6.** In a terminal, `tty` prints a device such as `/dev/pts/2`; in a pipeline it prints `not a tty`, because the process has no controlling terminal.

**7.** Login shell: `echo $SHELL`. `#!/bin/sh` uses the program `/bin/sh` points to, which is `dash` on Ubuntu. The file that decides it is the symlink itself, visible with `ls -l /bin/sh`.

## Intermediate

**8.** On this system `man -w ls` prints `/usr/share/man/man1/rust-ls.1.gz`, showing the page documents the Rust implementation. On a GNU system it would print `ls.1.gz`. The implication: options may differ from what GNU documentation says.

**9.** `x="a b"; printf '<%s>\n' $x` prints two lines; with `"$x"` it prints one.

**10.** `LC_ALL=C locale charmap` prints `ANSI_X3.4-1968`; `LC_ALL=C.UTF-8 locale charmap` prints `UTF-8`. A program under the first may reject or mangle non-ASCII input, and will sort differently.

**11.** `PS1='\u@\h:\w\$ '` then `cd /var/log`. The escapes are expanded each time the prompt is drawn.

**12.** `apropos "disk space"` suggests `df`, whose page is in section 1; the filesystem format is section 5.

**13.** In `~/.bashrc`: `HISTSIZE=10000`, `HISTFILESIZE=20000`, `HISTCONTROL=ignoreboth`, `shopt -s histappend`. Prove it by running the same command twice in one session and checking `history | tail -3` contains it once.

## Challenge

**14.** Cause: the script uses bash syntax (`[[ ]]`) but cron runs it with `/bin/sh`, which is dash on Ubuntu. Fix one: change the shebang to `#!/bin/bash`; trade-off is reduced portability. Fix two: rewrite the test as `[ ... ]`; trade-off is losing bash features such as pattern matching inside tests.

**15.** A six-command plan: `locale` on both servers; `locale charmap` on both; `head -1` of the file and `file` on it; `timedatectl` on both; run the import with `LC_ALL=C.UTF-8` explicitly; compare the sorted output under `LC_ALL=C` on both. That separates encoding, collation and time zone without changing the application.

**16.** The reply should say: the distribution's kernel is supported and patched by the vendor; the version number is not comparable with upstream; upgrading outside the package manager breaks signing, patching and support; if 6.12 is required for hardware support, the options are a newer distribution release or a vendor kernel, with a tested rollback and a maintenance window.

## Quiz answers

1. Hardware abstraction, scheduling, memory management, storage, protection.
2. A controlled crossing into kernel mode through which all privileged operations pass.
3. Kernel name, hostname, release, build string, architecture, operating system.
4. It is generated on demand by the kernel; it exists only as a view.
5. In `/etc`; the kernel does not know about service configuration.
6. Freezing a version and applying fixes from newer releases without changing the version number.
7. Arch and openSUSE Tumbleweed are rolling; Ubuntu LTS and Debian stable are fixed.
8. Long-term support: a published support window, stated on the distribution's release page.
9. Different release lines have different library versions; mixing them breaks dependencies and the package manager.
10. Patch cadence and upgrade planning.
11. Copyleft requires derivative distributions to use the same licence; permissive requires attribution only.
12. Distribution triggers the obligation, not internal use.
13. The AGPL adds an obligation to offer source to users who interact over a network.
14. Combining code under incompatible licences creates a distribution problem the administrator cannot resolve alone.
15. Device path for a terminal, or `not a tty`.
16. The console is the kernel's terminal; a pseudo-terminal is a software pair created by SSH or a terminal emulator.
17. Entering the file, reading it, executing (traversing) a directory.
18. `#!/bin/bash` declares the interpreter; without a shebang the calling shell decides.
19. Because `cd` must change the state of the shell process itself.
20. UTF-8 is ASCII-compatible for the first 128 values and covers all of Unicode, so old English text still works and everything else gains an encoding.
