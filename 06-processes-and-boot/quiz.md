# Module 06 quiz

Twenty questions. Answers and explanations in `solutions.md`, in the same order.

## Section 1: boot

1. What does the firmware do before loading a bootloader?
2. Where does UEFI look for the bootloader?
3. Where does BIOS look?
4. What does `initrd=` on the kernel command line refer to?
5. What does Secure Boot verify?
6. Is `grub.cfg` edited by hand, and if not, what is?
7. Which file holds GRUB defaults on Debian?
8. Which command regenerates the GRUB configuration on RHEL?
9. What does appending `init=/bin/bash` to the kernel line achieve?
10. How is that prevented?

## Section 2: kernel and initramfs

11. What does the kernel execute first from the initramfs?
12. Why does an initramfs exist at all?
13. Where do kernel modules for the running kernel live?
14. What happens if a storage driver needed for the root filesystem is missing from the initramfs?
15. When must the initramfs be regenerated?

## Section 3: processes

16. What is PID 1 on a modern Linux system?
17. What does `degraded` mean in `systemctl is-system-running`?
18. What does `active (exited)` mean?
19. What must you run after editing a unit file?
20. Why must you never kill PID 1?
