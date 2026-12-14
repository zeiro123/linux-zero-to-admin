# Lab 03: Build a small package

| | |
|---|---|
| Module | 07 |
| Time | 40 minutes |
| Environment | Disposable VM or container with build tools |

## Goal

Turn a compiled program into a package, install it, verify ownership and remove it cleanly.

## Scenario

A script and a compiled helper must reach twenty servers identically. Copying files has already caused version drift. You will package them instead.

## Setup

```bash
sudo apt install -y build-essential 2>/dev/null || sudo dnf groupinstall -y 'Development Tools'
mkdir -p /tmp/build && cd /tmp/build
printf '#include <stdio.h>
int main(void){printf("hello from package\n");return 0;}
' > hello.c
gcc -O2 -o hello hello.c && ./hello
mkdir -p stage/usr/local/bin
install -Dm755 hello stage/usr/local/bin/hello
```

## Tasks

1. Debian: write `stage/DEBIAN/control` with name, version, architecture, maintainer and description.
2. Debian: build with `dpkg-deb --build`, list contents, install, run, remove.
3. RHEL: write a minimal spec with `%install` and `%files`, build with `rpmbuild -bb`, query the payload, install, run, remove.
4. In both cases, prove the installed file belongs to your package.
5. Explain why the package is better than copying the binary.

## Hints

<details>
<summary>Hint 1</summary>

`dpkg-deb --build stage /tmp/hello_1.0_amd64.deb`

</details>

<details>
<summary>Hint 2</summary>

`rpm -qp --scripts out.rpm` shows any scriptlets; yours should have none.

</details>

<details>
<summary>Hint 3</summary>

`dpkg -S /usr/local/bin/hello` and `rpm -qf /usr/local/bin/hello` are the ownership proofs.

</details>

## Verification

```bash
dpkg -l hello 2>/dev/null | tail -1 || rpm -q hello-demo
/usr/local/bin/hello
dpkg -S /usr/local/bin/hello 2>/dev/null || rpm -qf /usr/local/bin/hello
```

Expected: your package name, the greeting, and the ownership mapping. After removal the file is gone and the query fails.

## Solution

Debian control file:

```text
Package: hello
Version: 1.0
Architecture: amd64
Maintainer: Lab <lab@example.invalid>
Section: utils
Priority: optional
Description: Hello from a built package
```

RHEL spec, in `~/rpmbuild/SPECS/hello.spec`, with `%install` creating `%{buildroot}/usr/local/bin/hello` from a `%{SOURCE0}` and `%files` listing that path. Then `rpmbuild -bb`.

A package carries version, dependency and ownership data, so twenty servers can be compared and patched; a copied binary has none of that.

## Cleanup

```bash
sudo dpkg -r hello 2>/dev/null; sudo rpm -e hello 2>/dev/null; rm -rf /tmp/build
```
