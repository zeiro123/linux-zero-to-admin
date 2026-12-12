# Lab 03: Prove what a hard link and a symlink really are

| | |
|---|---|
| Module | 02 |
| Time | 30 minutes |
| Environment | Any lab shell with a writable filesystem |

## Goal

Demonstrate the difference between a hard link and a symbolic link using inode numbers, link counts and deletion behaviour.

## Scenario

A backup vendor claims it stores fourteen daily copies of a 2 GB file in 2 GB of space. You must explain how, and demonstrate the mechanism on a small file, so that the team understands what can and cannot be pruned.

## Setup

```bash
mkdir -p ~/lab/links && cd ~/lab/links
printf 'original content\n' > data.txt
```

## Tasks

1. Create a hard link and a symlink to `data.txt`.
2. Show all three inodes and link counts side by side.
3. Append to `data.txt` and show what each name now contains.
4. Delete `data.txt` and show which names still work.
5. Explain the link count of the symlink and the size it reports.
6. Try to create a hard link across filesystems and record the error.

## Hints

<details>
<summary>Hint 1</summary>

`stat -c '%i %h %F %n' *` prints inode, link count, type and name for every entry.

</details>

<details>
<summary>Hint 2</summary>

`/tmp` is often a different filesystem from your home directory; `findmnt -T /tmp` and `findmnt -T ~` tell you.

</details>

<details>
<summary>Hint 3</summary>

A symlink's size is the length of the target path string, and its link count is one because the link itself is a single inode with one name.

</details>

## Verification

```bash
stat -c '%i %h %n' data.txt hard.txt
readlink soft.txt
```

Expected: identical inode and link count 2 for the hard link; the symlink prints its stored path.

## Solution

```bash
cd ~/lab/links
ln data.txt hard.txt
ln -s data.txt soft.txt
stat -c '%i %h %F %n' data.txt hard.txt soft.txt
```

`data.txt` and `hard.txt` share an inode and report 2 links. `soft.txt` has a different inode, one link, and size equal to the length of `data.txt`.

Appending to `data.txt` changes the content seen through all three names, because two are the same inode and the third points at it. Deleting `data.txt` leaves `hard.txt` intact with link count 1; `soft.txt` becomes dangling and fails at lookup.

Across filesystems:

```bash
ln ~/lab/links/hard.txt /tmp/hard-cross 2>&1
```

Expect `failed to create hard link ... Invalid cross-device link`. That is the inode-uniqueness limit, not a permissions problem.

## Cleanup

```bash
cd ~ && rm -rf ~/lab/links
```
