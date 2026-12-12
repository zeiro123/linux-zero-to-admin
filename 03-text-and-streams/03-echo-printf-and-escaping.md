---
title: echo, printf and escaping
module: 03
lesson: 03
difficulty: beginner
time: 20 minutes
prerequisites: [03-02]
---

# echo, printf and escaping

| | |
|---|---|
| Difficulty | Beginner |
| Estimated time | 20 minutes |
| Prerequisites | Lesson 03.02 |

## What you will be able to do

- Predict what `echo` will do with backslashes and options, and when it will surprise you.
- Use `printf` for output that must be exact: padding, numbers, tabs.
- Escape characters in double quotes and single quotes correctly.
- Explain why scripts should prefer `printf`.

## Why it matters

Two hosts produce slightly different CSV files because one used `echo -e` and the other `echo`, and the receiving system rejects one of them. A report is unreadable because columns are ragged, and the fix is one `printf` format instead of five `echo` calls.

`echo` is the most-used and least-reliable output command in shell. Knowing where it fails is what makes scripts portable.

## In plain language

`echo` prints what you give it, plus a newline. `printf` prints according to a template, like a form with blanks.

For a quick line, `echo` is fine. For anything another program will read, use the form.

## Technically

`echo` is a shell builtin, and its handling of `-n`, `-e` and backslashes varies between implementations and between shells. POSIX leaves the behaviour of options and backslash escapes unspecified, which is why `echo` output can differ between `bash`, `dash` and a vendor shell.

`printf` follows the C library's format rules: a format string with `%s`, `%d`, `%f`, and escapes such as `\n`, `\t`, `\\`. It does not add a newline unless the format says so, and it repeats the format for extra arguments.

## Diagram

```mermaid
flowchart LR
    E["echo -e 'a\tb'"] --> S1[Shell builtin, implementation-specific]
    P["printf 'a\tb\n'"] --> S2[Format string, defined by POSIX]
    S1 --> O1[May print a tab, or literal backslash-t]
    S2 --> O2[Always a tab, then a newline]
```

Only the second route is predictable across systems.

## Commands

### printf

```bash
printf '%s-%03d\n' host 7
printf 'name\tqty\napples\t12\n'
```

```text
host-007
name	qty
apples	12
```

Line by line: `%s` takes a string, `%03d` an integer padded to three digits with zeros, `\n` a newline. The second command contains real tab characters in the output; the format string writes them with `\t`, which is why the columns align in a terminal and in a file.

### Percent signs and escapes

```bash
printf '100%%\n'
printf 'a\tb\n'
```

```text
100%
a	b
```

Line by line: `%%` prints a literal percent sign; a bare `%` would be read as the start of a conversion. `\t` is a tab. In a double-quoted string the shell would not process `\t`; `printf` does, which is why the escape belongs in the format, not in the shell quoting.

### echo and its flags

```bash
echo -n "no newline"; echo
echo -e "tab\there"
```

```text
no newline
tab	here
```

Line by line: `-n` suppresses the newline; the following `echo` provides one. `-e` enables backslash escapes. Without `-e`, some shells print `tab\there` literally, and some do not: that inconsistency is the reason for the next section.

## Files and configuration

| Setting | Effect |
|---|---|
| `shopt -s xpg_echo` | Makes bash's `echo` interpret escapes by default |
| `SHELLOPTS` | Shows current shell options |
| `$'...'` quoting | Bash-specific escape expansion, does not need `echo -e` |

## Guided walkthrough

1. Print a padded table row.

   ```bash
   printf '%-10s %5d\n' apples 12
   ```

2. Print a percent sign.

   ```bash
   printf '100%% complete\n'
   ```

3. Compare `echo` and `printf` with a tab.

   ```bash
   echo -e 'a\tb'
   printf 'a\tb\n'
   ```

4. Show that the shell does not expand `\t` in double quotes.

   ```bash
   echo "a\tb"
   ```

5. Use bash's own escape quoting.

   ```bash
   printf '%s\n' $'line\tone'
   ```

## Common mistakes

### `printf: %d: invalid number`

Cause: a string where a number was expected, often an empty variable.

Fix: quote and validate, or use `%s`. `printf '%d' ""` fails; `printf '%s' ""` prints nothing.

### Newline missing at the end of a file

Cause: `printf` without `\n`.

Fix: add it, or use `echo` when the exact bytes do not matter. Many tools treat a missing final newline as a malformed last line.

### Backslashes disappear

Cause: double quotes allow the shell to process `\` before `echo` or `printf` sees it.

Fix: single-quote the format string, so the escape reaches the tool.

### `echo` output differs between two servers

Cause: different shells or different `echo` implementations.

Fix: use `printf` in anything that another program consumes.

## Security notes

- Format strings built from user input are a real risk in C programs; in shell, a `%` in data passed as the format produces wrong output. Pass data as arguments: `printf '%s\n' "$var"`.
- Terminal escape sequences print as control characters; `cat -v` reveals them.
- Do not `printf` a password into a log line.

## Who uses this

- System administrators: reports and CSV generation.
- DevOps engineers: templates and generated configuration files.
- Network engineers: CLI output formatting on appliances.
- Security practitioners: log forging via control characters is a known trick.
- Support staff: exact output matters when reproducing a user's report.

## Debian and RHEL differences

| Item | Debian family | RHEL family |
|---|---|---|
| `/bin/sh` echo | dash, no `-e` | bash, may honour `-e` |
| `printf` | coreutils builtin or `/usr/bin/printf` | same |
| `xpg_echo` default | off | off |

## Exercises

**Beginner.** Print three aligned columns with `printf`, using a width of ten for the first and five for the second.

**Intermediate.** Produce a line containing a tab, a percent sign and a newline, using one `printf` call.

**Challenge.** Write a script fragment that prints a value safely even if it contains `%`, backslashes or a leading dash, and explain why `printf "$var"` is wrong.

## Knowledge check

1. Why is `echo` unreliable across systems?
2. What does `%03d` do?
3. How do you print a literal percent sign?
4. Why single-quote a `printf` format string?
5. What does `printf` do with more arguments than conversions?

## Summary and further reading

`printf` is the predictable output tool: formats, widths and escapes defined by the standard. `echo` is convenient and inconsistent. Use `printf` whenever another program reads the output.

- POSIX `printf`: <https://pubs.opengroup.org/onlinepubs/9799919799/utilities/printf.html>
- bash builtins: <https://www.gnu.org/software/bash/manual/html_node/Bash-Builtins.html>

## Navigation

Previous: [head, tail and following logs](02-head-tail-and-following-logs.md)
Next: [Standard input, output and error](04-stdin-stdout-stderr.md)
Module: [Module 03 overview](README.md)
