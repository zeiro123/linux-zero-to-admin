---
title: Arrays
module: 11
lesson: 07
difficulty: intermediate
time: 25 minutes
prerequisites: [11-06]
---

# Arrays

| | |
|---|---|
| Difficulty | Intermediate |
| Estimated time | 25 minutes |
| Prerequisites | Lesson 11.06 |

## What you will be able to do

- Create and iterate indexed and associative arrays.
- Quote array expansions so elements survive spaces.
- Explain why `${arr[@]}` and `${arr[*]}` differ.
- Recognise when an array is the right structure and when it is not.

## Why it matters

Arrays are how you keep a list without re-splitting it on every expansion. Most scripts that "lose" arguments with spaces are using a string where an array belonged.

## In plain language

An indexed array maps numbers to values; an associative array maps strings to values. Expansions are the trap: unquoted, elements split again.

## Technically

| Syntax | Meaning |
|---|---|
| `a=(one "two words")` | Indexed array |
| `declare -A m=([k]=v)` | Associative array |
| `${a[0]}` | One element |
| `${a[@]}` | All elements, each a word |
| `${#a[@]}` | Count |
| `${!a[@]}` | Indices or keys |
| `"${a[*]}"` | One joined string |

Quoted `"${a[@]}"` expands to one word per element; unquoted it splits each element again.

## Diagram

```mermaid
flowchart LR
    A["a=(one 'two words')"] --> Q{"${a[@]}"}
    Q -->|quoted| T[two elements intact]
    Q -->|unquoted| S[three words]
```

The quotes preserve the element boundaries you created.

## Commands

### Elements and their boundaries

```bash
arr=(one "two words" three)
echo "len=${#arr[@]}"; echo "idx1=${arr[1]}"
for e in "${arr[@]}"; do echo "elem:[$e]"; done
for e in ${arr[@]}; do echo -n "[$e]"; done; echo
```

```text
len=3
idx1=two words
elem:[one]
elem:[two words]
elem:[three]
[one][two][words][three]
```

Line by line: the quoted loop kept three elements. The unquoted loop produced four, because `two words` split again. Both loops read the same array; only the quoting differs.

### Associative arrays

```bash
declare -A map=([a]=1 [b]=2)
echo "assoc=${map[b]}"
for k in "${!map[@]}"; do echo "$k=${map[$k]}"; done
```

```text
assoc=2
a=1
b=2
```

Line by line: `${!map[@]}` yields the keys; indexing with each key retrieves the value. Iteration order is not guaranteed, so sort the keys when output must be stable.

## Files and configuration

| Syntax | Purpose |
|---|---|
| `arr+=(x)` | Append |
| `unset 'arr[1]'` | Remove one element |
| `arr=()` | Empty it |
| `IFS=, read -ra f <<< "$csv"` | Split into an array |
| `mapfile -t lines < file` | Read lines into an array |

## Guided walkthrough

1. Build an array from a command and iterate safely.

   ```bash
   mapfile -t files < <(find /etc -maxdepth 1 -name '*.conf' | head -3); printf '%s\n' "${#files[@]}"; printf '<%s>\n' "${files[@]}"
   ```

2. Append and remove.

   ```bash
   a=(1 2); a+=(3); unset 'a[1]'; echo "${a[*]}"; echo "len=${#a[@]}"
   ```

3. Use an associative array as a lookup table.

   ```bash
   declare -A code=([ok]=0 [usage]=2); echo "usage=${code[usage]}"
   ```

4. Collect arguments into an array and forward them.

   ```bash
   f() { local -a args=("$@"); echo "forwarding ${#args[@]}"; g "${args[@]}"; }; g() { printf '<%s>\n' "$@"; }; f "a b" c
   ```

## Common mistakes

### Unquoted `${arr[@]}`

Cause: the loop looks like the quoted version.

Fix: `"${arr[@]}"` everywhere.

### `arr = (1 2)` with spaces

Cause: it reads like assignment.

Fix: no spaces around `=` in array assignment.

### Associative array without `declare -A`

Cause: it silently becomes indexed and keys become 0.

Fix: `declare -A` first, and mind that `local -A` is needed inside functions.

### Iterating a command's output instead of using `mapfile`

Cause: `for x in $(cmd)` is habitual.

Fix: `mapfile -t` preserves lines exactly.

## Security notes

- Arrays are the safe way to build command lines: `cmd "${args[@]}"` cannot be re-split or glob-expanded by accident.
- Never build a command string and pass it to `eval`; arrays plus `"${args[@]}"` are the alternative.
- Element indices are not security boundaries; do not rely on position for authorisation.
- `mapfile` reads into memory; a huge list is a memory problem.

## Who uses this

- System administrators: lists of hosts, files, mounts.
- DevOps engineers: argument lists and configuration maps.
- Network engineers: device inventories.
- Security practitioners: avoiding re-splitting of untrusted data.
- Support staff: scripts that lost arguments.

## Debian and RHEL differences

| Item | Debian family | RHEL family |
|---|---|---|
| Associative arrays | bash 4+ | bash 4+ |
| `mapfile` | bash 4+ | bash 4+ |
| `local -a` | bash | bash |

## Exercises

**Beginner.** Create a three-element array with one element containing a space and print each element on its own line.

**Intermediate.** Read a file into an array with `mapfile` and print the number of lines and the first line.

**Challenge.** Rewrite a script that builds a command with `eval` so that it uses an array, and explain what injection it no longer permits.

## Knowledge check

1. What does `"${a[@]}"` expand to?
2. How do you get the number of elements?
3. What does `declare -A` create?
4. Why must `=` be unspaced in assignment?
5. How do you read a file into an array?

## Summary and further reading

Arrays keep lists intact; quoting keeps elements intact. Use `"${a[@]}"` for iteration and `mapfile` for input, and reserve strings for things that are genuinely one value.

- `man 1 bash` section on ARRAYS
- `man 1 bash` on `mapfile`

## Navigation

Previous: [Functions](06-functions.md)
Next: [User input with read](08-user-input-and-read.md)
Module: [Module 11 overview](README.md)
