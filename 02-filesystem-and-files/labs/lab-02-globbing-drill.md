# Lab 02: Globbing drill with a planted file set

| | |
|---|---|
| Module | 02 |
| Time | 30 minutes |
| Environment | Any lab shell |

## Goal

Predict exactly which files a pattern matches before running the command, and prove it.

## Scenario

A cleanup script is proposed that deletes `*.tmp` and `*.bak` files nightly. Before anyone approves it, you must show what it would match in a realistic directory, including the cases that would surprise a reviewer.

## Setup

```bash
mkdir -p ~/lab/glob && cd ~/lab/glob
touch report.txt report1.txt report10.txt notes.md .hidden.tmp
mkdir -p old logs
touch old/report.txt logs/app.log logs/app.log.1
```

Expected result of setup: nine files across three directories, one of them hidden.

## Tasks

1. Predict, then print, the matches for `*.txt` and for `report?.txt`.
2. Show that `report10.txt` is missed by `?` but matched by `*`.
3. Predict the matches for `[rn]*` and for `[!r]*`.
4. Show that `*` does not match `.hidden.tmp` and that `.*` does.
5. Write a pattern matching only the `.txt` files under `old/`, without recursion.
6. Count the matches for `*.tmp` and explain what the command actually receives when the count is zero.

## Hints

<details>
<summary>Hint 1</summary>

`printf '%s\n' PATTERN | wc -l` counts what the shell passed. If the pattern did not match, the count is 1 and the line is the literal pattern.

</details>

<details>
<summary>Hint 2</summary>

`shopt -s nullglob` changes the zero-match case; test it in a subshell so you do not change your session.

</details>

<details>
<summary>Hint 3</summary>

Character classes test one character at a time: `[rn]*` means "starts with r or n", not "contains r or n".

</details>

## Verification

```bash
printf '%s\n' *.txt
printf '%s\n' report?.txt
printf '%s\n' *tmp
```

Expected: two `.txt` files at top level, one match for `report?.txt` (`report1.txt`), and the literal `*tmp` because nothing matches.

## Solution

1. `*.txt` gives `report.txt report1.txt report10.txt`; `report?.txt` gives only `report1.txt`.
2. `?` is exactly one character, so `report10.txt` needs `report??.txt`.
3. `[rn]*` matches `report*` and `notes.md`; `[!r]*` matches `notes.md` and the two directory names, not the report files.
4. `*` skips `.hidden.tmp`; `.*` matches it and also `.` and `..` in some shells, so use `.[!.]*` for dotfiles only.
5. `old/*.txt` matches `old/report.txt`, and does not descend into `old/old` if it existed.
6. `*.tmp` matches nothing, so the command receives the literal string `*.tmp`; with `nullglob` it receives nothing at all. That difference is why cleanup scripts need `failglob` or an explicit check.

## Cleanup

```bash
cd ~ && rm -rf ~/lab/glob
```
