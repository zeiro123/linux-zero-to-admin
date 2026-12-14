---
title: Swap
module: 08
lesson: 06
difficulty: intermediate
time: 25 minutes
prerequisites: [08-05]
---

# Swap

| | |
|---|---|
| Difficulty | Intermediate |
| Estimated time | 25 minutes |
| Prerequisites | Lesson 08.05 |

## What you will be able to do

- Create swap as a partition or a file and enable it.
- Set and interpret `swappiness`.
- Size swap sensibly and explain the trade-offs.
- Recognise when swap use is a symptom rather than a cause.

## Why it matters

Swap is not "extra memory": it is disk space the kernel uses to move inactive pages out of RAM. A system that swaps heavily is telling you something about memory pressure, and the fix is usually not more swap.

It also matters for hibernation, which needs swap at least as large as RAM.

## In plain language

When memory is short, the kernel moves pages nobody is using to disk and brings them back when needed.

It is slow, but far better than the out-of-memory killer choosing a process to lose.

## Technically

Swap space can be a partition, a file, or zram (compressed RAM). The kernel tracks swap priority; `swappiness` (0 to 200, default 60) biases how eagerly anonymous pages are reclaimed.

`free` and `/proc/meminfo` report swap use. `vmstat` shows `si` and `so`, swap-in and swap-out rates, which are the numbers that actually indicate trouble.

Hibernation requires swap on a block device that can be found at resume; swap files work on some setups if the resume offset is configured.

## Diagram

```mermaid
flowchart LR
    R[RAM full] --> S[Kernel moves inactive pages]
    S --> D[Swap on disk]
    D -->|page needed| R2[Read back, slow]
    R2 --> P[Process continues]
```

Swap trades latency for survival.

## Commands

### Creating a swap file

```bash
dd if=/dev/zero of=/swapfile bs=1M count=128 status=none
chmod 600 /swapfile
mkswap /swapfile
```

```text
Setting up swapspace version 1, size = 128 MiB (134213632 bytes)
no label, UUID=e4100df0-94e1-464a-b9d8-06a5758cbfb4
```

Line by line: `dd` writes real blocks, not a sparse file; `chmod 600` is required, since a world-readable swap file leaks whatever the kernel writes there. `mkswap` writes the header and prints the UUID. Note the contrast with `truncate`, which creates a sparse file: `mkswap` refuses that with "contains holes or other unsupported extents", which is a real error you will meet.

### Enabling it: what worked, and what did not

```bash
swapon /swapfile
```

```text
swapon: /swapfile: swapon failed: Invalid argument
```

Line by line: this sandbox's root filesystem is an overlay, and the kernel refuses to use a file on it as swap. The failure is environmental, not a fault in the command: on a normal ext4 or XFS system the same two commands succeed and `swapon --show` then lists the file. Run this lesson in a VM, where the labs are designed to be done.

## Files and configuration

| Item | Purpose |
|---|---|
| `/proc/sys/vm/swappiness` | 0 to 200, default 60 |
| `/etc/fstab` | `UUID=... none swap sw 0 0` |
| `zram` | Compressed swap in RAM |
| `/proc/meminfo` | `SwapTotal`, `SwapFree` |
| `vmstat 1` | `si`/`so` rates |

## Guided walkthrough

1. Check current swap.

   ```bash
   free -m | sed -n '3p'; swapon --show
   ```

2. Create and enable a file, in a VM.

   ```bash
   sudo dd if=/dev/zero of=/swapfile bs=1M count=512 status=none
   sudo chmod 600 /swapfile; sudo mkswap /swapfile; sudo swapon /swapfile
   swapon --show; free -m | sed -n '3p'
   ```

3. Persist it.

   ```bash
   echo '/swapfile none swap sw 0 0' | sudo tee -a /etc/fstab
   ```

4. Inspect the tuning.

   ```bash
   cat /proc/sys/vm/swappiness; sysctl vm.swappiness=10; cat /proc/sys/vm/swappiness
   ```

## Common mistakes

### `swapon: Invalid argument` on a container

Cause: swap is not supported on the filesystem, commonly overlay.

Fix: test in a VM; production hosts use real block devices.

### `mkswap: contains holes`

Cause: the file was made with `truncate` or `fallocate` on a filesystem that does not support unwritten extents for swap.

Fix: `dd` from `/dev/zero`, or `fallocate` on ext4 where supported.

### Adding swap to fix slowness

Cause: swap use looks like the problem.

Fix: heavy swapping is memory pressure. Find what is consuming memory; more swap makes it slower, not faster.

### Hibernation fails

Cause: swap smaller than RAM, or not configured for resume.

Fix: swap at least the size of RAM, plus the resume configuration.

## Security notes

- Swap contains whatever was in memory, including keys and passwords; it must be mode 600 and ideally encrypted with the rest of the disk.
- Suspend-to-disk writes all of RAM to swap; on an unencrypted disk that is a data exposure.
- zram keeps swapped pages in RAM compressed, which is fast and leaves no disk trace.
- `swappiness` is not a security control, but aggressive swap can be a denial-of-service amplifier.

## Who uses this

- System administrators: sizing and tuning.
- DevOps engineers: container memory limits instead of swap.
- Network engineers: appliance memory behaviour.
- Security practitioners: swap as a forensic source and a leak risk.
- Support staff: "the server is slow" with swap full.

## Debian and RHEL differences

| Item | Debian family | RHEL family |
|---|---|---|
| Default swappiness | 60 | 30 on some tuned profiles |
| zram packages | `zram-tools` | `zram-generator` |
| Hibernation default | available | available |

## Exercises

**Beginner.** Report current swap size, use and swappiness.

**Intermediate.** Create a swap file, enable it, prove it is active, then disable and remove it.

**Challenge.** A server with 64 GiB RAM swaps constantly and runs slowly. Write the investigation order and the two changes you would consider, with the cost of each.

## Knowledge check

1. What does swap do?
2. What does swappiness control?
3. Why must a swap file be mode 600?
4. Why did `swapon` fail in this container?
5. When is more swap the wrong answer?

## Summary and further reading

Swap extends memory onto disk at the cost of latency, and heavy use is a symptom of memory pressure. Create it with `dd`, protect it, and tune swappiness deliberately.

- `man 8 mkswap`, `man 8 swapon`, `man 5 proc` (vm.swappiness)
- `man 8 zramctl`

## Navigation

Previous: [/etc/fstab and persistent mounts](05-etc-fstab-and-persistent-mounts.md)
Next: [LVM](07-lvm.md)
Module: [Module 08 overview](README.md)
