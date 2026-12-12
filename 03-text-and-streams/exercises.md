# Module 03 exercises

Three tiers. Attempt each before reading `solutions.md`.

## Beginner

1. Print the first two and last two lines of a file in two commands, and explain why `head` and `tail` are cheaper than `cat`.
2. Produce three aligned columns with `printf`, using a width of eight for the first.
3. Send a command's error to one file and its output to another, and prove both files exist.
4. Explain the difference between `>` and `>>` with an example that would lose data.
5. Count the unique client addresses in a log with one pipeline.
6. Use a here document to send three lines to `wc -l`.

## Intermediate

7. Explain why `2>&1 > file` and `> file 2>&1` differ, with output from both.
8. Produce a report of HTTP status codes with counts, sorted descending.
9. Show that `uniq -c` needs sorted input, using data where the count is wrong without it.
10. Replace every comma with a semicolon in a CSV, previewing before writing.
11. Sum a numeric column with `awk` and format the result with `printf`.
12. Compare two versions of a file in unified diff format and explain the `@@` line.

## Challenge

13. A pipeline reports success but produced an empty file. List four causes and the check that identifies each.
14. Write a one-liner that finds the ten largest byte counts in a log with their paths, and explain the ordering of stages.
15. A configuration has a duplicated key. Write the `awk` program that prints the file with only the last occurrence of that key, and explain why `sed` struggles with this.
16. Design a safe bulk edit across 50 hosts: state the preview, the backup, the apply, the verification and the rollback, and one failure mode for each.
