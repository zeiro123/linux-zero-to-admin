# Lab 02: Break permissions and repair them

| | |
|---|---|
| Module | 05 |
| Time | 30 minutes |
| Environment | Disposable VM or container |

## Goal

Diagnose three broken permission states from symptoms only, then repair each with the smallest change.

## Scenario

A junior administrator reports three failures after a migration: a service cannot read its config, a directory cannot be entered by the group, and a script will not run. Each has a different cause.

## Setup

```bash
sudo groupadd -f ops
sudo useradd -m -G ops ops1 2>/dev/null
sudo mkdir -p /srv/app/conf /srv/app/bin
sudo sh -c 'echo setting=1 > /srv/app/conf/app.conf'
sudo sh -c 'printf "#!/bin/sh\necho ok\n" > /srv/app/bin/run.sh'
sudo chmod 600 /srv/app/conf/app.conf
sudo chmod 640 /srv/app /srv/app/conf
sudo chown root:ops /srv/app/conf/app.conf /srv/app/bin/run.sh
sudo chmod 640 /srv/app/bin/run.sh
```

## Tasks

1. As `ops1`, try to read the config. Record the error, then explain it using `namei -l`.
2. As `ops1`, try to `cd` into `/srv/app/conf`. Record the error and the missing bit.
3. As `ops1`, try to run `run.sh`. Explain why execute is not enough.
4. Repair all three with the smallest change each.
5. Prove each repair as `ops1`.

## Hints

<details>
<summary>Hint 1</summary>

`namei -l /srv/app/conf/app.conf` prints the mode of every path component.

</details>

<details>
<summary>Hint 2</summary>

A directory needs execute to be entered or traversed; the file's own mode is irrelevant until then.

</details>

<details>
<summary>Hint 3</summary>

Adding execute to `run.sh` alone is insufficient: an interpreter must read the script.

</details>

## Verification

```bash
sudo -u ops1 cat /srv/app/conf/app.conf
sudo -u ops1 sh -c 'cd /srv/app/conf && pwd'
sudo -u ops1 /srv/app/bin/run.sh
```

Expected: all three succeed after repair.

## Solution

1. The config is `600` root:root, so the group cannot read it: `chmod 640` and ensure group ownership.
2. The directories are `640`, so no execute: `chmod 750` on `/srv/app` and `/srv/app/conf`.
3. The script is `640`: `chmod 750`, and confirm the group owns it.

Smallest changes: one `chmod` per fault, no ownership change unless the group is wrong, and no `777`.

## Cleanup

```bash
sudo rm -rf /srv/app
```
