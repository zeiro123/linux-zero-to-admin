---
title: Here documents and here strings
module: 03
lesson: 07
difficulty: beginner
time: 20 minutes
prerequisites: [03-06]
---

# Here documents and here strings

| | |
|---|---|
| Difficulty | Beginner |
| Estimated time | 20 minutes |
| Prerequisites | Lesson 03.06 |

## What you will be able to do

- Feed multi-line input to a command without creating a file.
- Control whether variables expand inside the input, by quoting the delimiter.
- Use the indented form inside a script and the one-line form for a single string.
- Recognise where a here document is the wrong tool.

## Why it matters

Configuration generators, SQL scripts and interactive installers all need multi-line input. A here document gives it inline, with visible quoting rules, instead of scattering temporary files through a script.

Getting the quoting wrong is the classic bug: a password expands into the generated file, or a `$` that should have expanded does not.

## In plain language

A here document is a note you hand to a command: everything between two marker lines is the input.

A here string is the same idea for one line, handed over without the marker lines.

## Technically

`<<` starts a here document; the input continues until a line containing only the delimiter. If the delimiter is unquoted, the shell expands variables, command substitution and arithmetic inside the body; if quoted (`<<'EOF'`), the body is passed literally. `<<-` strips leading tabs, which lets you indent the body inside a function.

`<<<` is a here string: bash writes the string plus a newline to the command's standard input. It is not POSIX, and it does not work in `sh` on Debian.

Both are implemented as a temporary file or pipe behind the scenes; the difference from `echo |` is that no extra process is created.

## Diagram

```mermaid
flowchart LR
    D["<<EOF ... EOF"] -->|unquoted| E[Expansion happens]
    D -->|"<<'EOF'"| L[Literal text]
    H["<<< 'one line'"] --> S[String plus newline on stdin]
    E --> C[Command stdin]
    L --> C
    S --> C
```

One syntax, two expansion modes, decided by quoting the delimiter.

## Commands

### A here document

```bash
cat <<EOF
user=$USER
lines=$(wc -l < users.csv)
EOF
```

```text
user=student
lines=5
```

Line by line: `$USER` and `$(...)` were expanded by the shell before `cat` saw the text. The output is a small report. On the lab system the first line named the account running the shell; the value is replaced here with a generic name.

### Quoting the delimiter

```bash
cat <<'EOF'
user=$USER
EOF
```

```text
user=$USER
```

Line by line: quoting the delimiter disables expansion, which is what you want when generating a script that must contain variables itself.

### A here string

```bash
tr 'a-z' 'A-Z' <<< 'quoted text'
```

```text
QUOTED TEXT
```

Line by line: the string plus a newline became standard input. It replaces `echo 'quoted text' | tr ...` with one process fewer.

## Files and configuration

| Form | Expansion | Portability |
|---|---|---|
| `<<EOF` | Yes | POSIX |
| `<<'EOF'` | No | POSIX |
| `<<-EOF` | Yes, leading tabs stripped | POSIX |
| `<<<` | Yes | bash, ksh, zsh |

## Guided walkthrough

1. Expand a variable inside a document.

   ```bash
   name=student; cat <<EOF
   greeting for $name
   EOF
   ```

2. Stop the expansion.

   ```bash
   name=student; cat <<'EOF'
   greeting for $name
   EOF
   ```

3. Use indentation inside a script function.

   ```bash
   f() { cat <<-EOF
	   indented body
	   EOF
   }; f
   ```

4. Send a here document to a command that reads stdin, such as `wc`.

   ```bash
   wc -l <<EOF
   one
   two
   EOF
   ```

## Common mistakes

### `warning: here-document delimited by end-of-file`

Cause: the closing delimiter is missing, misspelled or indented when `<<-` was not used.

Fix: put the delimiter alone on a line with no spaces, matching case exactly.

### A password appears in a generated file

Cause: the delimiter was unquoted, so `$VAR` expanded.

Fix: quote the delimiter, and never put a secret in a document that lands on disk anyway.

### `<<<` fails in `sh`

Cause: here strings are not POSIX; dash does not support them.

Fix: use `printf '%s\n' "$var" |` in portable scripts.

### Tabs versus spaces in `<<-`

Cause: `<<-` strips tabs only, not spaces.

Fix: indent with tabs, or avoid the indented form.

## Security notes

- An unquoted here document expands command substitution, so a value containing `$(...)` executes it. Quote the delimiter when the body is data.
- Here documents are often written to a temporary file by the shell; do not assume the content never touches disk.
- Generated configuration files inherit the umask; check permissions before they hold credentials.

## Who uses this

- System administrators: generating configuration and SQL without temporary files.
- DevOps engineers: inline Dockerfiles and entrypoint scripts.
- Network engineers: pushing configuration blocks to a device.
- Security practitioners: exploit payloads and detection rules are written the same way.
- Support staff: sending a user a script to run.

## Debian and RHEL differences

| Form | Dash | Bash |
|---|---|---|
| `<<` and `<<-` | Yes | Yes |
| `<<<` | No | Yes |
| Quoted delimiter | Yes | Yes |

## Exercises

**Beginner.** Use a here document to send three lines to `wc -l` and record the count.

**Intermediate.** Show the same document with and without a quoted delimiter, and explain the difference in output.

**Challenge.** Write a function that generates a small script containing a literal `$HOME`, and explain which delimiter form makes that possible.

## Knowledge check

1. What ends a here document?
2. What changes when the delimiter is quoted?
3. What does `<<-` strip?
4. Why is `<<<` not portable to `sh`?
5. Why can an unquoted here document be dangerous with untrusted data?

## Summary and further reading

Here documents feed multi-line input inline; quoting the delimiter decides whether the shell expands the body. Here strings do the same for one line, in bash only. Both save temporary files and make quoting visible.

- `man 1 bash`, section REDIRECTION, subsection Here Documents
- POSIX here documents: <https://pubs.opengroup.org/onlinepubs/9799919799/utilities/V3_chap02.html>

## Navigation

Previous: [Pipes](06-pipes.md)
Next: [tee and xargs](08-tee-and-xargs.md)
Module: [Module 03 overview](README.md)
