# Module 11 exercises

Three tiers. Attempt each before reading `solutions.md`.

## Beginner

1. Write a script with a shebang that prints its own name and argument count.
2. Show the difference between `$v` and `"$v"` with a value containing spaces.
3. Write a test that reports whether a path is a readable file.
4. Loop over `.conf` files in `/etc` and print each name, safely.
5. Read two numbers with `read` and print their sum.

## Intermediate

6. Write a function that logs with a timestamp to stderr and returns non-zero on failure.
7. Parse `-v` and `-n COUNT` with `getopts` and prove both error paths.
8. Demonstrate that a variable set inside a piped `while` loop is lost, then fix it.
9. Add `trap` cleanup with `mktemp` to a script and prove it runs on failure.
10. Take a script with ShellCheck warnings and reduce them to zero.

## Challenge

11. Write a script that is safe to run twice, takes a lock, and exits non-zero only on a real failure.
12. Rewrite a `$(ls)` loop to handle filenames with spaces, newlines and quotes, and prove it.
13. Design the exit-code scheme for a backup tool and justify each code.
14. Convert a cron job to a timer and list what improves and what you lose.
