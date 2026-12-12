# Lab 03: Snapshot and rollback drill

| | |
|---|---|
| Module | 00 |
| Time | 30 minutes |
| Environment | VirtualBox or KVM, with `ubu-lab` from Lab 01 |

## Goal

Practise destroying a system and recovering it in under two minutes, until it is boring.

## Scenario

An exercise in module 08 will ask you to shrink a filesystem and back. If it goes wrong, rebuilding costs an hour. Recovery should cost one action. This drill exists so that the recovery action is muscle memory before you need it.

## Setup

1. `ubu-lab` from Lab 01, with the `fresh-install` snapshot.
2. At least 6 GB free disk on the host.
3. A stopwatch, or the `time` builtin.

Expected result of setup: `VBoxManage snapshot ubu-lab list` shows `fresh-install`.

## Tasks

1. Boot `ubu-lab` and create evidence of the current state: a file in your home directory and one extra package installed.
2. Confirm the evidence exists.
3. Restore the `fresh-install` snapshot.
4. Boot and check whether the file and the package are still there.
5. Repeat the cycle three times, timing each restore.
6. Write down the elapsed time for each of the three runs and the difference between the first and the third.

## Hints

<details>
<summary>Hint 1</summary>

Restoring a snapshot discards everything written since it was taken, including package installation. That is the point of the drill.

</details>

<details>
<summary>Hint 2</summary>

Take the snapshot while the machine is off if you want a faster, more reliable restore; a running machine's snapshot includes memory state.

</details>

<details>
<summary>Hint 3</summary>

`VBoxManage snapshot ubu-lab restore fresh-install` can be run with the machine off. With it running, the interface asks you to confirm and may need a moment.

</details>

## Verification

Before restore:

```bash
ls -l ~/evidence.txt
dpkg -l | grep -c '^ii'
```

After restore:

```bash
ls -l ~/evidence.txt || echo "gone, as intended"
dpkg -l | grep -c '^ii'
```

Expected: the file is gone and the package count returns to the value from the snapshot. If the file survives, you restored into a clone or you are looking at a different machine.

## Solution

1. Boot and create evidence: `echo drill > ~/evidence.txt`, then `sudo apt install -y cowsay`.
2. Confirm: the file exists, and the package count has increased by at least one.
3. Shut down the machine cleanly: `sudo poweroff`.
4. Restore: `VBoxManage snapshot ubu-lab restore fresh-install`.
5. Start the machine and check: `ls ~/evidence.txt` fails, `dpkg -l | grep cowsay` returns nothing.
6. Repeat three times, recording the time from "restore command issued" to "login prompt available".
7. Typical times are seconds to half a minute on local storage. If yours is minutes, the disk is on a slow medium or the snapshot includes a large memory image.

An alternative with KVM: `virsh snapshot-revert ubu-lab fresh-install`, then `virsh start ubu-lab`.

## Cleanup

Leave the machine at the `fresh-install` snapshot with nothing extra installed. Delete any throwaway snapshots you created during the drill: `VBoxManage snapshot ubu-lab delete <name>`.
