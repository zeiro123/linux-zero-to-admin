# Lab 01: Build and tear down a directory tree

| | |
|---|---|
| Module | 02 |
| Time | 25 minutes |
| Environment | Any lab shell |

## Goal

Create a documented directory layout, populate it, inspect it, and remove it without leaving residue.

## Scenario

A small application needs a layout that separates configuration, data and logs so that a backup can take two directories and a deployment can replace a third. You are asked to build it and document it.

## Setup

1. A shell in your lab machine.
2. A working directory: `mkdir -p ~/lab/module02 && cd ~/lab/module02`.

Expected result of setup: the directory exists and is empty.

## Tasks

1. Create `app/{conf,data,logs,bin}` with one command.
2. Put a placeholder file in each directory with meaning: a config, a data file, a log, a script.
3. Give the script a timestamp in the past with `touch -t`.
4. Produce a long listing of the whole tree, including hidden files.
5. Record the total size with `du -sh`.
6. Write a four-line README in `app/` stating what may be deleted and what must be backed up.
7. Remove the tree with a command that would have refused if you had typed the path wrongly.

## Hints

<details>
<summary>Hint 1</summary>

`mkdir -p app/{conf,data,logs,bin}` creates four directories in one command. Brace expansion is explained in lesson 02.07.

</details>

<details>
<summary>Hint 2</summary>

`find app -maxdepth 2 -printf '%M %u %g %s %p\n'` gives a machine-readable listing without needing `tree`.

</details>

<details>
<summary>Hint 3</summary>

To remove safely: `ls -la app`, then `rm -ri app`. For a scripted version, `rm -rf -- "app"` with the path quoted and no glob.

</details>

## Verification

```bash
find app -maxdepth 2 | sort
du -sh app
stat -c '%n %a %y' app/bin/* 
```

Expected: four directories plus their files, a size under 100K, and the script's timestamp in the past.

## Solution

```bash
mkdir -p ~/lab/module02/app/{conf,data,logs,bin}
echo "port=8080" > ~/lab/module02/app/conf/app.conf
echo "id,name" > ~/lab/module02/app/data/records.csv
echo "started" > ~/lab/module02/app/logs/app.log
printf '#!/bin/sh\necho ok\n' > ~/lab/module02/app/bin/run.sh
chmod 750 ~/lab/module02/app/bin/run.sh
touch -t 202601010900 ~/lab/module02/app/bin/run.sh
find ~/lab/module02/app -maxdepth 2 | sort
du -sh ~/lab/module02/app
```

A backup of this layout takes `conf` and `data`; `logs` is regenerated and `bin` comes from the deployment. Writing that down is the part that survives staff changes.

## Cleanup

```bash
ls -la ~/lab/module02/app
rm -ri ~/lab/module02/app
```

Confirm `~/lab/module02` is empty, then remove it if you do not need the notes.
