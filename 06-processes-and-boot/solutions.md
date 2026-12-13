# Module 06 solutions

Worked answers, in the order of `exercises.md`.

## Beginner

**1.** `[ -d /sys/firmware/efi ] && echo UEFI || echo legacy`, and state the output.

**2.** `uname -r`, `cat /proc/cmdline`, `ps -p 1 -o comm=`.

**3.** `systemctl list-units --type=service --no-pager --no-legend | head -5`.

**4.** `S` is interruptible sleep; `R` is running or runnable.

**5.** `kill -l | head -3` prints SIGHUP through SIGUSR1 with numbers.

## Intermediate

**6.** Edit `GRUB_TIMEOUT` in `/etc/default/grub`, run `update-grub`, then `grep 'set timeout' /boot/grub/grub.cfg`.

**7.** `systemd-analyze` and `systemd-analyze blame | head -3`.

**8.** `nice -n 10 sleep 60 &`, `ps -o ni= -p $!`, then `renice -n 15 -p $!` and repeat.

**9.** A valid unit, `systemd-analyze verify`, `systemctl enable` prints the `multi-user.target.wants` symlink.

**10.** `journalctl -b -1 -p err`; the previous boot holds the failure that caused the reboot, which the current boot cannot show.

## Challenge

**11.** `User=app`, `AmbientCapabilities=CAP_NET_BIND_SERVICE` (or a port redirect), `ProtectSystem=strict` with `ReadWritePaths=/var/lib/app`, `NoNewPrivileges=yes`. A unit cannot stop an application from writing to the network or protect against a kernel bug.

**12.** `app.timer` with `OnCalendar=` and `Persistent=true`; `app.service` with `Type=oneshot` and `StandardOutput=journal`. Overlap is avoided because systemd will not start a second instance of the same service while one is active.

**13.** Check `/proc/cmdline` for the `root=` value, verify the device exists, then check the initramfs for the storage module. Most likely a missing driver or UUID change. Kernel parameter fixes are bootloader-side; initramfs fixes require regenerating the archive.

**14.** The application holds an open file descriptor to the renamed file, so writes continue to the rotated copy. Fix with `postrotate` reload or `copytruncate`; the first needs the application to support reopening, the second can lose lines written during the copy.

## Quiz answers

1. The first program that runs, which initialises hardware and loads the bootloader.
2. On the EFI System Partition, as an EFI application.
3. In the first sector of the boot disk, the MBR.
4. The initramfs archive the bootloader passed to the kernel.
5. The signature of each component in the boot chain.
6. A generated file; you edit `/etc/default/grub` and run `update-grub` or `grub2-mkconfig`.
7. `/etc/default/grub`.
8. `grub2-mkconfig -o /boot/grub2/grub.cfg`.
9. It starts a shell as root, bypassing the login.
10. Set a GRUB password.
11. `/init` from the unpacked initramfs.
12. It provides drivers and tools to mount the real root.
13. In `/lib/modules/$(uname -r)`.
14. Boot fails before the real root is mounted.
15. After adding drivers, changing storage, or installing a kernel.
16. systemd.
17. That at least one unit failed.
18. A oneshot that completed and is kept active as a marker.
19. `systemctl daemon-reload`.
20. The kernel panics.
