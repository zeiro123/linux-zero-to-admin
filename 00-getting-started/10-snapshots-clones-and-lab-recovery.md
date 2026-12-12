---
title: Snapshots, clones and lab recovery
module: 00
lesson: 10
difficulty: beginner
time: 30 minutes
prerequisites: [00-03, 00-04]
---

# Snapshots, clones and lab recovery

| | |
|---|---|
| Difficulty | Beginner |
| Estimated time | 30 minutes |
| Prerequisites | Lessons 00.03 and 00.04 |

## What you will be able to do

- Choose between a snapshot, a clone and an export for a given job.
- Name and schedule snapshots so that recovery is obvious six weeks later.
- Recover a machine to a known state in seconds.
- Explain the three ways a snapshot fails you.

## Why it matters

A module 08 exercise will ask you to shrink a filesystem. Done wrongly, it destroys the root filesystem and the machine will not boot. With a snapshot, the recovery is one command and the lesson continues. Without one, the evening ends in a reinstall, and the lesson you were learning is replaced by the lesson of losing your work.

Recovery discipline is also what separates a lab from a test server. On a test server, "roll back" means a change request and an argument. In a lab it means a command.

## In plain language

A snapshot is a bookmark, not a photocopy. It records where you were, so you can return. It does not create a second copy of the book in another building.

A clone is a photocopy: another machine, independent, taking its own disk space. An export is a parcel: the whole machine packed into one file that can be moved or archived.

## Technically

A **snapshot** records the state of a virtual disk at a point in time. Depending on the hypervisor it may be a differencing disk (only changes are written afterwards) or a point-in-time reference. Restoring discards every write since the snapshot. Memory state may be included, which is convenient and costs disk.

A **clone** creates a second virtual machine. A **full clone** copies every block and is independent. A **linked clone** shares the parent's base disk and stores only differences, so it is fast and small, and it breaks if the parent is deleted or moved.

An **export** writes the machine and its disks into a single archive, usually OVA. It is portable and slow, and it is the right tool for keeping a known-good lab image for a year.

None of these is a backup. A snapshot lives on the same disk as the machine and is lost with it. Lesson 13.16 covers backups that survive hardware failure.

## Diagram

```mermaid
flowchart TD
    B[Base disk] --> S1[Snapshot 1: after install]
    S1 --> S2[Snapshot 2: before module 08]
    S2 --> W[Work happens here]
    W -->|restore| S2
    B --> C1[Full clone: independent copy]
    B --> L1[Linked clone: shares base, breaks if base moves]
    S2 --> E[Export to OVA: portable archive]
```

The snapshot chain grows from the base disk; a clone branches into a separate machine; an export flattens everything into one file.

## Commands

### VBoxManage snapshot

Purpose: create, list and restore snapshots.

```bash
VBoxManage snapshot ubu-lab take before-lvm "clean install, updated"
VBoxManage snapshot ubu-lab list
VBoxManage snapshot ubu-lab restore before-lvm
```

| Subcommand | Effect |
|---|---|
| `take <name> [description]` | Create a snapshot |
| `list` | Show the snapshot tree |
| `restore <name>` | Return the machine to that snapshot |
| `delete <name>` | Remove a snapshot, merging its changes |

Run with the machine powered off for the most predictable result. Restoring a running machine may need confirmation and takes longer because memory state is involved.

### VBoxManage clonevm

Purpose: copy a machine.

```bash
VBoxManage clonevm ubu-lab --name ubu-lab-2 --register --mode all
```

| Option | Effect |
|---|---|
| `--name` | Name of the new machine |
| `--register` | Add it to the machine list |
| `--mode all` | Full clone, independent disks |
| `--mode link` | Linked clone, shares the base disk |
| `--snapshot <name>` | Clone from a snapshot rather than the current state |

Use `--mode all` for anything you intend to keep. Linked clones are for short-lived, disposable test machines, and they fail in confusing ways if the parent is moved.

### VBoxManage export and import

Purpose: produce and restore a portable archive.

```bash
VBoxManage export ubu-lab --output ubu-lab-clean.ova
VBoxManage import ubu-lab-clean.ova --vsys 0 --vmname ubu-lab-restored
```

The file is large, roughly the size of the used disk. Store it off the machine if it matters.

### KVM equivalents

```bash
virsh snapshot-create-as ubu-lab clean-install "post install"
virsh snapshot-list ubu-lab
virsh snapshot-revert ubu-lab clean-install
virsh dumpxml ubu-lab > ubu-lab.xml
```

`dumpxml` is the configuration; the disk is a qcow2 file. Copying both is a complete machine backup.

### The repository's reset script

`scripts/lab-reset.sh` restores a named snapshot after checking that the machine and snapshot exist, so a mistyped name fails before anything changes.

```bash
bash scripts/lab-reset.sh ubu-lab fresh-install
```

It prints what it will do and refuses to run if the snapshot is missing.

## Files and configuration

| Path | Purpose |
|---|---|
| `~/VirtualBox VMs/<name>/Snapshots/` | Snapshot differencing disks |
| `~/VirtualBox VMs/<name>/<name>.vbox` | Machine configuration, including the snapshot tree |
| `<name>.ova` | Exported appliance, a tar archive with an `.ovf` descriptor |
| `/var/lib/libvirt/images/<name>.qcow2` | KVM disk image |
| `/etc/libvirt/qemu/<name>.xml` | KVM machine configuration |

| Concept | Contains | Use when |
|---|---|---|
| Snapshot | Disk state, optionally memory | Undo before a risky exercise |
| Full clone | Independent machine | Another machine for a second lab |
| Linked clone | Machine plus a small delta | Many throwaway machines from one base |
| Export | Machine plus disks in one file | Archive or move a lab image |

## Guided walkthrough

1. Power off `ubu-lab` cleanly.

   ```bash
   sudo poweroff
   ```

2. Take a snapshot with a name that states the reason and the date.

   ```bash
   VBoxManage snapshot ubu-lab take "2026-12-12-before-lvm" "module 08 practice"
   ```

3. List snapshots and confirm the name and description.

   ```bash
   VBoxManage snapshot ubu-lab list
   ```

4. Start the machine, install something inconsequential, and power off again.

5. Restore the snapshot and prove the change is gone.

   ```bash
   VBoxManage snapshot ubu-lab restore "2026-12-12-before-lvm"
   ```

6. Make a full clone, start it, and change its hostname. Confirm the original is unaffected.

   ```bash
   VBoxManage clonevm ubu-lab --name ubu-lab-clone --register --mode all
   ```

7. Export the clean machine once, and record where the file is kept and how large it is.

8. Delete the clone when finished, and delete a stray snapshot with `delete` so the chain stays short.

## Common mistakes

### The snapshot is gone after moving the machine folder

Cause: snapshots are relative to the machine folder, and the configuration references paths.

Fix: do not move a machine with snapshots. Export to OVA, then import at the destination. If you must move, use the VirtualBox media manager rather than the file manager.

### A linked clone stops working

Cause: the parent disk was deleted, moved or had a snapshot merged.

Fix: rebuild the linked clone, or use full clones for anything you keep. Linked clones are disposable by design.

### Disk full after many snapshots

Cause: each snapshot keeps the old blocks; heavy writing grows every differencing disk.

Fix: keep a short chain, delete snapshots you no longer need, and check `VBoxManage list hdds` for sizes. A 25 GB machine with five snapshots can occupy far more than 25 GB.

### Restoring does not restore the network address

Cause: the address came from DHCP and the lease is held by the hypervisor, not the snapshot.

Fix: expect the address to change or to be reassigned; use a reservation, or configure a static address in the guest as module 09 teaches.

## Security notes

- A snapshot may contain credentials, keys and history that you deleted afterwards. It is part of the machine's data footprint; handle it as you would the disk.
- An exported OVA is a copy of the whole machine. Store it somewhere with the same protections as the guest, and delete it when the lab is rebuilt.
- Do not snapshot a machine that holds real data and then share the image.
- Deleting a snapshot merges changes; deleting the wrong one can return data you thought was removed.

## Who uses this

- System administrators: snapshot before a risky change, then verify the change, then remove the snapshot.
- DevOps engineers: the same idea is an immutable image or a rebuilt environment.
- Network engineers: image snapshots for router labs, alongside configuration backups.
- Security practitioners: restore to a known-clean state after every exercise.
- Support staff: reproduce a user's state, then discard it.

## Debian and RHEL differences

| Task | Debian family guest | RHEL family guest |
|---|---|---|
| Clean shutdown | `sudo poweroff` | `sudo poweroff` |
| Guest additions | `virtualbox-guest-utils` | `virtualbox-guest-additions` from the vendor ISO |
| Snapshot tool | `VBoxManage`, `virsh` | `VBoxManage`, `virsh` |

The hypervisor commands are identical; only guest packages differ.

## Exercises

**Beginner.** Create three snapshots with names that state the reason, list them, and restore the middle one.

**Intermediate.** Clone a machine in full and in linked mode. Compare disk usage of the three machines and explain the difference.

**Challenge.** Export a machine, delete it, import the archive under a new name, and verify that the hostname, users and installed packages survived.

## Knowledge check

1. What does a snapshot record, and what does it not contain?
2. When is a full clone the right choice over a linked clone?
3. Why does moving a machine folder break snapshots?
4. What is the difference between a snapshot and a backup?
5. What should a snapshot name contain, and why?

## Summary and further reading

Snapshots undo, clones duplicate, exports archive. Name snapshots by date and reason, keep chains short, use full clones for anything you keep, and remember that none of these survives losing the disk. `scripts/lab-reset.sh` makes routine restoration one command.

- VirtualBox snapshots: <https://www.virtualbox.org/manual/ch01.html#snapshots>
- VirtualBox cloning: <https://www.virtualbox.org/manual/ch01.html#clone>
- libvirt snapshot documentation: <https://libvirt.org/formatsnapshot.html>

## Navigation

Previous: [Cloud instances and cost safety](09-cloud-instances-and-cost-safety.md)
Next: [Module 01: Linux foundations](../01-linux-foundations/README.md)
Module: [Module 00 overview](README.md)
