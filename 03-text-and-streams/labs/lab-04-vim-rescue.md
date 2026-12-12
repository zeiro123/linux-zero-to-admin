# Lab 04: Rescue a broken configuration in vim

| | |
|---|---|
| Module | 03 |
| Time | 30 minutes |
| Environment | Any lab shell with vim |

## Goal

Repair a configuration file using vim alone, with no other tools, and leave a valid result.

## Scenario

A service will not start because its configuration file has three faults: a duplicated key, a line with the wrong indentation, and a comment marker that was removed. You have console access and vim is the only editor available.

## Setup

```bash
mkdir -p ~/lab/m03v && cd ~/lab/m03v
printf 'listen = 127.0.0.1:8080\nworkers = 4\nworkers = 8\n timeout = 30\n This is a note\n' > broken.conf
cp broken.conf broken.conf.orig
```

## Tasks

1. Open the file and enable line numbers.
2. Delete the duplicate `workers` line, keeping the intended one.
3. Fix the leading space on `timeout`.
4. Turn the note line into a comment.
5. Save, exit, and verify with `grep` and `diff`.
6. Quit without saving once, to prove you can.

## Hints

<details>
<summary>Hint 1</summary>

`:set number` shows lines. `dd` deletes a line. `x` deletes a character under the cursor.

</details>

<details>
<summary>Hint 2</summary>

`I` inserts at the start of the line; that is how you add or restore a `#`.

</details>

<details>
<summary>Hint 3</summary>

`Esc` then `:q!` exits without saving; `:wq` saves and exits.

</details>

## Verification

```bash
grep -n 'workers\|timeout\|note' broken.conf
diff broken.conf.orig broken.conf
```

Expected: one `workers` line with `8`, `timeout = 30` with no leading space, and the note line starting with `#`.

## Solution

```bash
vim broken.conf
:set number
```

Move to the line containing `workers = 4`, press `dd`. Move to the `timeout` line, press `x` once to remove the leading space. Move to the note line, press `I`, type a hash and a space, press `Esc`. Then `:wq`.

Verify with `grep -n` and `diff`, which should show exactly three changed lines and the deleted duplicate.

## Cleanup

```bash
cd ~ && rm -rf ~/lab/m03v
```
