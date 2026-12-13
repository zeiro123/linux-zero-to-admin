# Module 07 exercises

Three tiers. Attempt each before reading `solutions.md`.

## Beginner

1. Count installed packages on your system.
2. Show the installed and candidate version of one package and its repository.
3. List three files owned by a package and map one back to it.
4. Explain the difference between `apt update` and `apt upgrade`.
5. State what `rc` means in `dpkg -l`.

## Intermediate

6. Install a package, hold it, show the hold, then unhold it.
7. Verify a package's integrity on both families and interpret a non-silent result.
8. Stage a source install with `DESTDIR` and list the files it would place.
9. Build a deb or an rpm from a staged tree and prove ownership after install.
10. Show what a reboot would be required for on your system, with the command used.

## Challenge

11. A vendor requires its repository. Write the entry, key handling and pin you would use, and the reasons for each choice.
12. A server runs a source-built version of a library that the distribution also provides. Explain the risks, how you would detect it, and the two ways to resolve it.
13. Write a patch policy for a ten-server fleet with a four-hour weekly window, covering staging, rollback, restart verification and evidence.
14. An auditor asks which third-party repositories you trust and why. Produce the answer from the system itself, with commands.
