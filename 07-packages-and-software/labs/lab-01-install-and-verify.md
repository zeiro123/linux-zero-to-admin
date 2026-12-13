# Lab 01: Install, verify and remove a package

| | |
|---|---|
| Module | 07 |
| Time | 30 minutes |
| Environment | Disposable VM or container, Debian or RHEL family |

## Goal

Take one package from "available" to "removed" while recording the state at every step, on both families if you can.

## Scenario

You must prove to an auditor that a package was installed, verified, held during a freeze and cleanly removed. Evidence, not assertions.

## Tasks

1. Record the package's installed and candidate versions before doing anything.
2. Install it and record the exact version installed.
3. Show three files it owns and map one file back to the package.
4. Verify its contents against the recorded checksums.
5. Hold it, prove a hold is in effect, then unhold.
6. Remove it and show the remaining state, on Debian including the difference between remove and purge.

## Hints

<details>
<summary>Hint 1</summary>

`apt-cache policy bc` or `dnf info bc` gives versions before install.

</details>

<details>
<summary>Hint 2</summary>

`rpm -V bc` is silent when intact; `debsums` must be installed on Debian.

</details>

<details>
<summary>Hint 3</summary>

On Debian, `dpkg -l bc` shows `rc` after remove and nothing after purge.

</details>

## Verification

Debian family:

```bash
apt-cache policy bc | head -4
sudo apt-get install -y bc
dpkg -L bc | head -3; dpkg -S /usr/bin/bc
sudo apt-mark hold bc; apt-mark showhold; sudo apt-mark unhold bc
sudo apt-get remove -y bc; dpkg -l bc | tail -1
sudo apt-get purge -y bc; dpkg -l bc 2>&1 | tail -1
```

RHEL family:

```bash
dnf -q info bc | head -4
sudo dnf -y install bc
rpm -ql bc | head -3; rpm -qf /usr/bin/bc
rpm -V bc; echo "verify=$?"
sudo dnf -y remove bc; rpm -q bc
```

## Solution

The evidence set is: version before, version installed, three owned paths, the owner mapping, a silent verify with exit 0, the hold listing, and the post-removal state. On Debian the states progress `ii` to `rc` to absent; on RHEL the package is simply gone.

## Cleanup

```bash
sudo apt-get purge -y bc 2>/dev/null; sudo dnf -y remove bc 2>/dev/null; true
```
