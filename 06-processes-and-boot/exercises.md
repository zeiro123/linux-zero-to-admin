# Module 06 exercises

Three tiers. Attempt each before reading `solutions.md`.

## Beginner

1. Determine whether your machine booted under UEFI or legacy BIOS, with evidence.
2. Print the kernel release, command line and PID 1.
3. List the first five service units and their states.
4. Show a process in `S`, one in `R`, and explain the difference.
5. List the first ten signals with their numbers.

## Intermediate

6. Change the GRUB timeout in a lab VM, regenerate, and prove the generated file changed.
7. Show the three slowest units at boot and the total boot time.
8. Start a process at nice 10, then change it to 15, proving both values.
9. Write a oneshot unit, verify it, enable it, and show the symlink `enable` created.
10. Show errors from the previous boot and explain why that boot matters.

## Challenge

11. A service must bind port 443, run as a dedicated user, and be unable to write outside `/var/lib/app`. Write the unit, name the directive for each requirement, and state one thing the unit cannot enforce.
12. A nightly job must catch up after downtime, never overlap, and log its output. Write both units and explain each directive.
13. A server fails with "unable to mount root fs". Write the diagnosis order, the most likely cause, and the fix, distinguishing kernel parameters from initramfs contents.
14. An application stops writing to its log after rotation. Explain the mechanism, the two fixes, and the risk of each.
