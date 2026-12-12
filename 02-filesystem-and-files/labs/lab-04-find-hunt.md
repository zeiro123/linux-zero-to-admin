# Lab 04: Find the planted files

| | |
|---|---|
| Module | 02 |
| Time | 35 minutes |
| Environment | Any lab shell |

## Goal

Answer five audit questions with `find`, safely, and document each expression.

## Scenario

An auditor asks for five lists before the end of the day: large files, recently modified files, world-writable files, setuid binaries and files with multiple hard links. Each answer must be reproducible as a command, not assembled by hand.

## Setup

```bash
mkdir -p ~/lab/hunt/{a,b,c}
printf 'x\n' > ~/lab/hunt/a/small.txt
head -c 2000000 /dev/urandom > ~/lab/hunt/b/large.bin
touch -d '2026-01-01' ~/lab/hunt/c/old.txt
touch ~/lab/hunt/c/recent.txt
chmod 666 ~/lab/hunt/b/world.txt 2>/dev/null || { touch ~/lab/hunt/b/world.txt; chmod 666 ~/lab/hunt/b/world.txt; }
ln ~/lab/hunt/a/small.txt ~/lab/hunt/a/small-link.txt
```

Expected result: a tree with one large file, one old file, one new file, one world-writable file and one file with two names.

## Tasks

1. List files larger than 1 MB under the tree.
2. List files modified after 1 December 2026.
3. List world-writable regular files.
4. List files with a link count greater than one.
5. List setuid files under `/usr`, stopping at the filesystem boundary.
6. For each command, add the option that would make it safe to convert into a delete.

## Hints

<details>
<summary>Hint 1</summary>

Sizes accept suffixes: `-size +1M`. Times accept dates with `-newermt`.

</details>

<details>
<summary>Hint 2</summary>

World-writable is `-perm -0002`; setuid is `-perm -4000`. The leading `-` means "at least these bits".

</details>

<details>
<summary>Hint 3</summary>

Add `-xdev` to stop at the filesystem boundary, and `-type f` to exclude directories that match the permission test.

</details>

## Verification

```bash
find ~/lab/hunt -type f -size +1M
find ~/lab/hunt -type f -newermt '2026-12-01'
find ~/lab/hunt -type f -perm -0002
find ~/lab/hunt -type f -links +1
find /usr -xdev -type f -perm -4000 2>/dev/null | head -3
```

Expected: one file per question, except setuid, which depends on what is installed.

## Solution

```bash
find ~/lab/hunt -type f -size +1M -printf '%s %p\n'
find ~/lab/hunt -type f -newermt '2026-12-01' -printf '%TY-%Tm-%Td %p\n'
find ~/lab/hunt -type f -perm -0002 -printf '%M %p\n'
find ~/lab/hunt -type f -links +1 -printf '%i %n\n' -print
find /usr -xdev -type f -perm -4000 2>/dev/null
```

Safety option: every one of these should keep `-print` (or `-printf`) and add `-maxdepth` if the tree is large. Before any `-delete`, run the identical expression with `-print` and compare the count with `wc -l`. `-xdev` is the option that prevents a search from wandering onto network mounts.

## Cleanup

```bash
cd ~ && rm -rf ~/lab/hunt
```
