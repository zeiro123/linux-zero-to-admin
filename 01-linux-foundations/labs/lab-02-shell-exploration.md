# Lab 02: Explore the shell without changing anything

| | |
|---|---|
| Module | 01 |
| Time | 40 minutes |
| Environment | Any lab shell, ideally bash on your Ubuntu machine |

## Goal

Predict what the shell will do to a command line before you press Enter, and prove it.

## Scenario

A junior colleague pastes a command from a tutorial and it does something unexpected: three arguments instead of one, or a glob that expanded to a hundred files. You are asked to explain why, in a way they can reproduce.

## Setup

1. A shell in your lab machine.
2. A working directory with a few harmless files.

```bash
mkdir -p ~/lab/shell && cd ~/lab/shell
touch "file one.txt" "file two.txt" plain.txt
```

Expected result of setup: three files exist; two have spaces in their names.

## Tasks

1. Show the difference between `$var` and `"$var"` with a value containing spaces.
2. Show brace expansion producing several arguments without creating files.
3. Show glob expansion matching the three files, then prevent it with quotes.
4. Show command substitution inside double quotes and inside single quotes.
5. Show how `--` changes the treatment of a name beginning with a dash.
6. Record each prediction before you run it, then the actual result.

## Hints

<details>
<summary>Hint 1</summary>

`printf '<%s>\n' $x` versus `printf '<%s>\n' "$x"` makes the splitting visible by printing one bracket pair per argument.

</details>

<details>
<summary>Hint 2</summary>

`echo {a,b,c}` expands before `echo` runs, so `echo` receives three arguments. `echo "{a,b,c}"` receives one.

</details>

<details>
<summary>Hint 3</summary>

`touch -- -dashfile` creates a file whose name starts with a dash; `rm -- -dashfile` removes it. Without `--`, both commands treat the name as an option.

</details>

## Verification

```bash
x="one two"
printf '<%s>\n' $x
printf '<%s>\n' "$x"
```

Expected: four lines then two lines. If both produce the same output, you quoted both or neither.

## Solution

1. Unquoted `$x` splits into two arguments; quoted stays one.
2. `echo {a,b,c}` gives `a b c` as three arguments; the braces are expanded by the shell.
3. `echo *.txt` lists the matching filenames; `echo "*.txt"` prints the pattern.
4. `echo "$(date +%F)"` prints the date; `echo '$(date +%F)'` prints the text.
5. `--` ends option parsing, so a filename starting with `-` is treated as an operand.
6. Recorded predictions are the point: a correct prediction means you understood the expansion order, not that you memorised an example.

An alternative for task 4: `echo "$(printf 'a b')"` versus `echo "$(printf 'a b')"` with quotes removed shows both command substitution and word splitting in one line.

## Cleanup

```bash
rm -rf ~/lab/shell
```

Confirm with `ls ~/lab` that the directory is gone.
