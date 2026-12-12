# Module 03 solutions

Worked answers, in the order of `exercises.md`.

## Beginner

**1.** `head -2 f; tail -2 f`. Both read only the part they need; `cat` reads the whole file and sends it to the terminal, which is wasted work and scrollback.

**2.** `printf '%-8s %5s %5s\n' NAME QTY PRICE`.

**3.** `cmd > out.txt 2> err.txt`, then `wc -c < out.txt` and `cat err.txt`.

**4.** `>` truncates before the command runs; `echo second > log` destroys `first`. `>>` appends.

**5.** `awk '{print $1}' access.log | sort -u | wc -l`.

**6.** `wc -l <<EOF` followed by three lines and `EOF` prints 3.

## Intermediate

**7.** Redirections are evaluated left to right: in `2>&1 > file`, stderr copies the terminal, then stdout goes to the file, so errors stay on screen; in `> file 2>&1`, stdout goes to the file first, then stderr follows it.

**8.** `awk '{print $9}' access.log | sort | uniq -c | sort -rn`.

**9.** `printf 'a\nb\na\n' | uniq -c` gives three lines with count 1 each; `sort` first gives `2 a` and `1 b`.

**10.** `sed 's/,/;/g' file | head`, then `sed -i.bak 's/,/;/g' file` and `diff`.

**11.** `awk '{s += $10} END {printf "%d\n", s}' access.log` gives 4845.

**12.** `diff -u old new`; the `@@ -1,3 +1,3 @@` hunk header names the line ranges in each file that the following block covers.

## Challenge

**13.** Causes: the glob matched nothing; the input file was missing and stderr was discarded; `>` truncated the file being read; the pipeline's first stage failed while the last succeeded. Checks: count matches before running, keep stderr during diagnosis, use a temporary file, and set `pipefail`.

**14.** `awk '{print $10, $7}' access.log | sort -rn | head -10`. Stage order: extract fields, sort numerically descending on the first field, take ten.

**15.** `awk -F= '/^workers/ {last=$0; next} {print} END {print last}'` moves the matched line to the end, which is not the same as "keep only the last occurrence in place". `sed` struggles because it has no associative state across lines beyond the hold space, which makes this awkward rather than impossible.

**16.** Preview with `sed 's/.../.../'`; back up with `-i.bak`; apply per host with a verification step that compares a checksum; roll back by restoring the backup. Failure modes: pattern matches unintended lines; backup overwritten by a second run; service reloaded before verification; multiple hosts edited in parallel without per-host results.

## Quiz answers

1. It matches lines, not files.
2. 0 match, 1 no match, 2 error.
3. When using `+`, `?`, `|` or `()` as operators.
4. It prints nothing and reports only the status.
5. It anchors the pattern to the start of the line, so commented or indented variants do not match.
6. It prints what it is given plus a newline, with implementation-specific escapes.
7. It prints according to a format, without an implicit newline.
8. A literal percent sign.
9. Descriptors 0, 1 and 2.
10. Because buffered data would otherwise be lost on a crash.
11. Left to right, before the command runs.
12. It truncates the file first.
13. `2>&1` copies the current stdout; order decides the destination.
14. It surfaces failures in any pipeline stage.
15. A pipeline stage runs in a subshell.
16. It counts adjacent duplicates only.
17. Lexical, unless `-n` is used.
18. It compares numbers rather than strings.
19. A small editor with on-screen keys and no modes.
20. Normal, insert, command (and visual); `Esc` returns to normal.
