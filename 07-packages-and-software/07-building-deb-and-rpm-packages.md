---
title: Building deb and rpm packages
module: 07
lesson: 07
difficulty: advanced
time: 40 minutes
prerequisites: [07-06]
---

# Building deb and rpm packages

| | |
|---|---|
| Difficulty | Advanced |
| Estimated time | 40 minutes |
| Prerequisites | Lesson 07.06 |

## What you will be able to do

- Describe the anatomy of a `.deb` and an `.rpm`.
- Build a working package on each family from a staged tree.
- Read the metadata that controls dependencies and installation.
- Explain why packaging your own software beats copying files.

## Why it matters

A staged source build is deployable but not manageable. Turning it into a package gives you version tracking, dependency declarations, clean removal and a way to ship it to twenty servers identically.

This is the step that converts "files on a machine" into "software on a fleet".

## In plain language

A `.deb` is an `ar` archive containing a control area and a data archive. An `.rpm` is a single file with a header of metadata and a compressed payload.

Both are just files plus a manifest, which means you can build one in a few minutes.

## Technically

**deb anatomy**: `debian-binary`, `control.tar.*` (with `control`, `md5sums`, maintainer scripts), `data.tar.*` (the filesystem tree). `dpkg-deb --build` assembles a directory; `dpkg-buildpackage` drives the fuller `debian/` workflow with source packages.

**rpm anatomy**: lead, signature header, main header (name, version, release, dependencies, scriptlets, file list), payload. `rpmbuild -bb` builds binary packages from a `.spec` and `%files`.

## Diagram

```mermaid
flowchart LR
    T[Staged tree] --> C[control or spec metadata]
    C --> B[dpkg-deb or rpmbuild]
    B --> P[deb or rpm]
    P --> I[Install]
    I --> D[(Database)]
```

Metadata is what turns a tarball into a package.

## Commands

### A deb, built and proven

```bash
dpkg-deb --build /tmp/stage /tmp/hello-demo_1.0_amd64.deb
dpkg -c /tmp/hello-demo_1.0_amd64.deb | head -3
```

```text
dpkg-deb: building package 'hello-demo' in '/tmp/hello-demo_1.0_amd64.deb'.
drwxr-xr-x root/root         0 2026-12-13 17:53 ./
drwxr-xr-x root/root         0 2026-12-13 17:53 ./usr/
drwxr-xr-x root/root         0 2026-12-13 17:53 ./usr/local/
```

Line by line: the build consumes the staged tree from lesson 07.06, including its `DEBIAN/control`. `dpkg -c` lists the contents, which is how you verify the payload before installing anything.

```bash
dpkg -i /tmp/hello-demo_1.0_amd64.deb
/usr/local/bin/hello
dpkg -L hello-demo
dpkg -S /usr/local/bin/hello
```

```text
Setting up hello-demo (1.0) ...
hello from source
/.
/usr
/usr/local
/usr/local/bin
/usr/local/bin/hello
hello-demo: /usr/local/bin/hello
```

Line by line: install, run, list, and map the file back to the package. The same file that was invisible in lesson 07.06 is now owned, listed and removable.

### An rpm, built and proven

```bash
rpmbuild -bb SPECS/hello-demo.spec
rpm -qpl /root/rpmbuild/RPMS/noarch/hello-demo-1.0-1*.rpm
rpm -ivh /root/rpmbuild/RPMS/noarch/hello-demo-1.0-1*.rpm
/usr/local/bin/hello
rpm -qf /usr/local/bin/hello
```

```text
/usr/local/bin/hello
Updating / installing...
hello-demo-1.0-1.el10                 ########################################
hello from rpm
hello-demo-1.0-1.el10.noarch
```

Line by line: `rpmbuild -bb` builds binary only, from a spec that declares `Name`, `Version`, `Release`, `License`, `BuildArch` and `%files`. The query list shows the payload, the install reports the NEVRA, and `rpm -qf` confirms ownership. The build emitted a warning about a missing `%changelog`, which is a quality issue, not a failure, and worth fixing in real packages.

## Files and configuration

| Family | Path | Purpose |
|---|---|---|
| deb | `DEBIAN/control` | Metadata |
| deb | `DEBIAN/postinst` | Maintainer script |
| deb | `debian/` | Full source-package workflow |
| rpm | `SPECS/*.spec` | Build recipe |
| rpm | `SOURCES/` | Tarballs and patches |
| rpm | `RPMS/`, `SRPMS/` | Output |

## Guided walkthrough

1. Build the deb from the staged tree.

   ```bash
   dpkg-deb --build /tmp/stage /tmp/hello-demo_1.0_amd64.deb
   dpkg -I /tmp/hello-demo_1.0_amd64.deb | head -6
   ```

2. Add a dependency and rebuild.

   ```text
   Depends: libc6 (>= 2.34)
   ```

3. Install, verify, remove.

   ```bash
   sudo dpkg -i /tmp/hello-demo_1.0_amd64.deb && dpkg -s hello-demo | head -3
   sudo dpkg -r hello-demo
   ```

4. On RHEL, build from a spec and inspect it.

   ```bash
   rpmbuild -bb ~/rpmbuild/SPECS/hello-demo.spec
   rpm -qpi ~/rpmbuild/RPMS/noarch/hello-demo-1.0-1*.rpm | head -8
   ```

## Common mistakes

### Package installs files the distribution owns

Cause: staging into `/usr/bin` with a name that already exists.

Fix: use `/usr/local` or a private prefix for local packages; never overwrite distribution files with a hand-built package.

### `Depends` omitted

Cause: the control file only had the minimum.

Fix: declare the runtime dependencies; the installation will then fail early instead of at run time.

### `%files` lists a path that was never created

Cause: `%install` did not produce it.

Fix: build and read the error; `rpmbuild` fails the build, which is the point.

### Removal leaves the directory

Cause: `dpkg -r` warned "directory not empty".

Fix: expected when the directory is shared; do not force it, and never `rm -rf` a shared path.

## Security notes

- You are building software that will run as root on install. Sign your packages and keep the key private.
- A local repository is the correct distribution method, not copying `.deb` files around.
- `rpmbuild` and `dpkg-buildpackage` run project-supplied scripts; build from reviewed sources.
- Record the source commit and build environment, or the package cannot be reproduced.

## Who uses this

- System administrators: internal tooling as packages.
- DevOps engineers: artefact pipelines and signed packages.
- Network engineers: appliance add-ons.
- Security practitioners: provenance and signing.
- Support staff: "install it the same way everywhere" is packaging.

## Debian and RHEL differences

| Item | Debian family | RHEL family |
|---|---|---|
| Quick build | `dpkg-deb --build` | `rpmbuild -bb` |
| Full workflow | `dpkg-buildpackage` | `rpmbuild -ba` |
| Metadata file | `DEBIAN/control` | `.spec` |
| Signing | `debsign`, `reprepro` | `rpmsign` |

## Exercises

**Beginner.** Build a deb from a staged tree and list its contents before installing.

**Intermediate.** Add a dependency to the control file, rebuild, and show it in `dpkg -I`.

**Challenge.** Package a small script for both families, with a man page, a dependency and a post-install step, and explain what a local signed repository adds.

## Knowledge check

1. What are the two archives inside a deb?
2. What does `rpmbuild -bb` produce?
3. What does `%files` control?
4. Why declare dependencies?
5. Why sign your own packages?

## Summary and further reading

Staged tree plus metadata equals package. `dpkg-deb --build` and `rpmbuild -bb` are the minimum viable builds; signing and a local repository make them shippable.

- `man 1 dpkg-deb`, `man 5 deb-control`, `man 8 rpmbuild`
- `man 5 rpm-spec`

## Navigation

Previous: [Building from source](06-building-from-source.md)
Next: [Patching and update strategy](08-patching-and-update-strategy.md)
Module: [Module 07 overview](README.md)
