---
title: Building from source
module: 07
lesson: 06
difficulty: intermediate
time: 30 minutes
prerequisites: [07-05]
---

# Building from source

| | |
|---|---|
| Difficulty | Intermediate |
| Estimated time | 30 minutes |
| Prerequisites | Lesson 07.05 |

## What you will be able to do

- Build and install a program from a tarball with `configure`, `make` and `make install`.
- Use `DESTDIR` and a prefix to stage an install instead of scattering files.
- Explain why an unmanaged install becomes invisible and how to find one.
- Name the case where building from source is the right answer.

## Why it matters

Source builds are how you get a version newer than the distribution ships, or a build option the distribution did not enable. They are also how a system accumulates files no package manager knows about, which is invisible until something breaks or is audited.

Knowing `DESTDIR` is the difference between a clean staged build and files landing in `/usr/local` that you cannot list later.

## In plain language

A tarball is source code. `./configure` checks the machine and writes a Makefile, `make` compiles, `make install` copies the result into the system.

`DESTDIR` makes that last step write into a temporary directory instead of the real one.

## Technically

- `./configure --prefix=/usr/local` decides where things go; default is usually `/usr/local`.
- `make -j<n>` compiles in parallel.
- `make install DESTDIR=/tmp/stage` installs into a staged tree, which is what package builders do.
- Dependencies must be present as development headers, which is why `build-essential` exists: `gcc` alone provides no libc headers.

## Diagram

```mermaid
flowchart LR
    T[Tarball] --> C[configure]
    C --> M[Makefile]
    M --> B[make]
    B --> S["make install DESTDIR"]
    S --> P[Staged tree]
    P --> Q[Package or copy]
```

Staging is the step that turns a build into something manageable.

## Commands

### The toolchain, and a real failure

```bash
gcc -O2 -o hello hello.c
```

```text
hello.c:1:10: fatal error: stdio.h: No such file or directory
    1 | #include <stdio.h>
      |          ^~~~~~~~~
compilation terminated.
```

Line by line: this is the failure you get with the compiler installed but not the headers. It is not a code error: `gcc` on Debian-family systems does not depend on `libc6-dev`. Installing `build-essential` fixes it, and that is why every from-source guide starts there.

### A working build

```bash
make
./hello
make install DESTDIR=/tmp/stage
find /tmp/stage -type f -perm -u+x
```

```text
gcc -O2 -o hello hello.c
hello from source
/tmp/stage/usr/local/bin/hello
```

Line by line: `make` runs the rule from the Makefile, the binary prints its greeting, and the staged install puts it under `/tmp/stage/usr/local/bin`. Nothing in the real filesystem changed: that is the point of `DESTDIR`.

## Files and configuration

| Item | Meaning |
|---|---|
| `--prefix=` | Install root, default `/usr/local` |
| `DESTDIR=` | Staging root, prepended at install time |
| `/usr/local/bin` | Usual prefix target |
| `pkg-config` | Finds library flags |
| `-dev` / `-devel` packages | Headers, required to compile |

## Guided walkthrough

1. Install the toolchain properly.

   ```bash
   sudo apt install build-essential        # Debian
   sudo dnf groupinstall 'Development Tools'  # RHEL
   ```

2. Unpack, configure, compile.

   ```bash
   tar xf project-1.0.tar.gz && cd project-1.0
   ./configure --prefix=/usr/local 2>&1 | tail -5
   make -j"$(nproc)" 2>&1 | tail -3
   ```

3. Stage the install and inspect it.

   ```bash
   make install DESTDIR=/tmp/stage
   find /tmp/stage -type f | head -10
   ```

4. Find later what a source build left behind.

   ```bash
   ls -l /usr/local/bin | head -5
   find /usr/local -newer /etc/hostname -type f 2>/dev/null | head -5
   ```

## Common mistakes

### `stdio.h: No such file or directory`

Cause: compiler without libc headers.

Fix: `build-essential` on Debian, `Development Tools` group on RHEL.

### Files scattered and untraceable

Cause: `make install` without `DESTDIR`, over years.

Fix: stage, then package; record what each build installed.

### Two versions in the path

Cause: a source build in `/usr/local/bin` shadowing the distribution binary in `/usr/bin`.

Fix: check `command -v` and `type -a`; remove or rename the old one.

### Build works, runtime fails

Cause: built against a library version that differs from the runtime one.

Fix: check `ldd` output; consider `-Wl,-rpath` deliberately, never blindly.

## Security notes

- `make install` runs as root and executes the project's build scripts; a tarball from an unverified source is root code execution.
- Verify release signatures or checksums before building; compare the hash with the project's published value.
- Unmanaged binaries do not appear in `dpkg -l` or `rpm -qa`, so vulnerability scanning will miss them.
- Prefer a distribution package or a packaged build in an internal repository; source builds should be rare and recorded.

## Who uses this

- System administrators: version-specific builds and drivers.
- DevOps engineers: reproducible builds and staged installs.
- Network engineers: appliance tooling.
- Security practitioners: unmanaged software is an inventory blind spot.
- Support staff: "the version is wrong" often means a source build in the path.

## Debian and RHEL differences

| Item | Debian family | RHEL family |
|---|---|---|
| Toolchain | `build-essential` | `@development-tools` |
| Header package | `libc6-dev` | `glibc-devel` |
| Default prefix | `/usr/local` | `/usr/local` |
| Package build dir | `debian/` | `SOURCES`, `SPECS` |

## Exercises

**Beginner.** Compile a one-file C program and explain what missing headers look like.

**Intermediate.** Stage an install with `DESTDIR` and list the files that would have been installed.

**Challenge.** A source build must be deployable to twenty identical servers. Write the process that keeps them consistent, and explain why copying the binary is not enough.

## Knowledge check

1. What does `./configure` do?
2. What does `DESTDIR` change?
3. What happens without libc headers?
4. Why are source installs invisible to package queries?
5. When is a source build justified?

## Summary and further reading

Configure, make, stage, install. `DESTDIR` keeps the system clean, headers are a separate dependency, and anything installed this way must be recorded somewhere.

- `man 1 make`, `man 1 gcc`
- GNU Coding Standards: <https://www.gnu.org/prep/standards/>

## Navigation

Previous: [snap and flatpak](05-snap-and-flatpak.md)
Next: [Building deb and rpm packages](07-building-deb-and-rpm-packages.md)
Module: [Module 07 overview](README.md)
