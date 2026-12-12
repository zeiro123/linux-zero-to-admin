---
title: Wildcards and brace expansion
module: 02
lesson: 07
difficulty: beginner
time: 25 minutes
prerequisites: [02-05]
---

# Wildcards and brace expansion

| | |
|---|---|
| Difficulty | Beginner |
| Estimated time | 25 minutes |
| Prerequisites | Lesson 02.05 |

## What you will be able to do

- Match filenames with `*`, `?` and character classes.
- Generate argument lists with brace expansion, including ranges and zero padding.
- Explain why globbing is not a regular expression, and why that matters.
- Predict exactly which files a pattern will match before running a destructive command.

## Why it matters

`rm *.log` in the wrong directory deletes every log the system has. `cp report?.txt` silently skips `report10.txt`. A script using `*.csv` picks up the output of the previous run and processes it twice.

Globbing is done by the shell before the command sees anything, so the command cannot protect you from a pattern that matched more than you intended.

## In plain language

A wildcard is a joker in a card game: it stands for anything. `*` stands for any characters, `?` for exactly one.

Brace expansion is different: it is not matching, it is generating. `{a,b,c}` becomes three words before anything else happens.

## Technically

**Pathname expansion** (globbing) happens during word splitting, after brace expansion and variable expansion. The shell replaces a word containing unquoted `*`, `?` or `[` with the sorted list of matching pathnames. If nothing matches, the word is left as it is, which is why a typo passes a literal `*.log` to the command.

| Pattern | Matches |
|---|---|
| `*` | Any string, including empty, but not `/` |
| `?` | Exactly one character |
| `[abc]` | One character from the set |
| `[a-z]` | One character in the range |
| `[!abc]` | One character not in the set |
| `**` | Recursive, only with `globstar` enabled in bash |

Dotfiles are not matched by `*` unless `dotglob` is set. Globs never match across `/`.

**Brace expansion** happens earlier and does not check whether the result exists, which is why `mkdir -p dir/{a,b,c}` creates all three.

Globbing is not a regular expression: `*` means "any characters", not "zero or more of the previous character"; `?` is one character, not "optional". Confusing the two is the most common source of patterns that match nothing.

## Diagram

```mermaid
flowchart LR
    W["rm report?.txt"] --> B[Brace expansion: none]
    B --> V[Variable expansion: none]
    V --> G[Globbing: report1.txt report2.txt]
    G --> C[rm runs with two arguments]
    X["rm report{1,2}.txt"] --> BX[Brace expansion: two words]
    BX --> CX[rm runs with two arguments, no matching step]
```

Two routes to the same command line. Only the first depends on what exists on disk.

## Commands

### Brace expansion

```bash
echo {a,b,c}{1,2}
echo {01..05}
echo img{0001..0003}.png
```

```text
a1 a2 b1 b2 c1 c2
01 02 03 04 05
img0001.png img0002.png img0003.png
```

Line by line: the first line is a Cartesian product: three letters times two digits gives six words. `{01..05}` is an integer range that preserves the zero padding because the ends are padded. `img{0001..0003}.png` is the standard way to generate image sequences, and it works even if no such files exist.

### Globbing

```bash
cd ~/lab/fs
ls docs/*.txt
ls -d [di]*
```

```text
docs/report-hard.txt
docs/report.txt
docs
images
```

Line by line: `docs/*.txt` matched two files, sorted. `[di]*` matched directories whose names start with `d` or `i`. A pattern with no match is passed through literally, so a command may receive `*.txt` as an argument.

### Counting matches before you act

```bash
printf '%s\n' ~/lab/fs/docs/*.txt | wc -l
```

Line by line: `printf` prints one path per line, and `wc -l` counts them. Running this before an `rm` or `chown` tells you how many arguments the command will receive; if the count is zero, the glob did not match and the command would receive the literal pattern.

## Files and configuration

| Shell option | Effect |
|---|---|
| `shopt -s nullglob` | An unmatched glob expands to nothing instead of staying literal |
| `shopt -s failglob` | An unmatched glob is an error, which stops the script |
| `shopt -s dotglob` | `*` also matches dotfiles |
| `shopt -s globstar` | `**` matches across directories |
| `shopt -s extglob` | Adds `?(...)`, `*(...)`, `+(...)` patterns |

For scripts that must be safe, `nullglob` or `failglob` is the difference between acting on nothing and acting on a literal filename called `*.txt`.

## Guided walkthrough

1. Generate a sequence without creating anything.

   ```bash
   echo {01..05}
   ```

2. Match files and count them before acting.

   ```bash
   printf '%s\n' ~/lab/fs/docs/*.txt | wc -l
   ```

3. Show that dotfiles are excluded by default.

   ```bash
   touch ~/lab/fs/.hidden && ls ~/lab/fs/*hidden 2>&1 | head -2
   ```

4. Show a character class working.

   ```bash
   ls -d ~/lab/fs/[di]*
   ```

5. Make a non-matching glob fail loudly.

   ```bash
   bash -c 'shopt -s failglob; ls /nonexistent/*.txt' 2>&1 | head -2
   ```

## Common mistakes

### `rm: cannot remove '*.log': No such file or directory`

Cause: the pattern matched nothing, and the literal string was passed.

Fix: check with `ls` or `printf` first; use `failglob` in scripts.

### A pattern matches too much

Cause: `*` crossed a directory boundary in the intent but not in the syntax, or `*` matched files you forgot existed.

Fix: count matches, narrow the pattern, or use `find -maxdepth 1`.

### `report?.txt` skipped `report10.txt`

Cause: `?` is exactly one character, so `10` needs `??`.

Fix: use `report*.txt` or `report[0-9][0-9].txt` depending on intent.

### Braces did not expand

Cause: the brace expression was quoted or the shell is `sh` (dash does not support it).

Fix: remove the quotes, or use a loop in a portable script.

## Security notes

- A filename can contain a newline or a leading dash; globs pass whatever exists. Use `--` and count matches before destructive commands.
- Globbing in a directory an attacker can write to lets them choose the argument list. Privileged scripts should operate on explicit paths or validate with `find`.
- `*` does not match dotfiles, which is a safety feature and also a way to miss configuration files.

## Who uses this

- System administrators: patterns for logs, backups and bulk permission changes.
- DevOps engineers: globs in build scripts are a common source of "deployed the wrong artefacts".
- Network engineers: same syntax in vendor shells, usually without brace expansion.
- Security practitioners: argument injection through filenames is a real class of bug.
- Support staff: explaining why `*.doc` did not match a file named `.doc`.

## Debian and RHEL differences

| Item | Debian family | RHEL family |
|---|---|---|
| Default shell for scripts | dash, no brace expansion | bash, brace expansion |
| `shopt` availability | bash only | bash only |

## Exercises

**Beginner.** Generate `file01.txt` to `file05.txt` with one brace expansion and print the result.

**Intermediate.** Write three patterns that match exactly the files you choose in `~/lab/fs/docs`, and prove the match count with `printf | wc -l`.

**Challenge.** Write a script fragment that deletes `*.tmp` files safely: it must refuse to run if the glob matches nothing, must not follow into subdirectories, and must not delete a file whose name begins with a dash.

## Knowledge check

1. When does globbing happen relative to brace expansion?
2. What happens when a glob matches nothing, by default?
3. Why does `*` not match dotfiles?
4. What is the difference between `?` in a glob and in a regular expression?
5. Which two shell options make an unmatched glob safe in a script?

## Summary and further reading

Brace expansion generates words; globbing replaces patterns with existing paths. Count matches before acting, quote patterns you do not want expanded, and set `failglob` or `nullglob` in scripts.

- bash pattern matching: <https://www.gnu.org/software/bash/manual/html_node/Pattern-Matching.html>
- bash brace expansion: <https://www.gnu.org/software/bash/manual/html_node/Brace-Expansion.html>

## Navigation

Previous: [file, stat and tree](06-file-stat-and-tree.md)
Next: [Hard links](08-hard-links.md)
Module: [Module 02 overview](README.md)
