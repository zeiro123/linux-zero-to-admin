# Lab 03: Rewrite configuration files with sed and awk

| | |
|---|---|
| Module | 03 |
| Time | 40 minutes |
| Environment | Any lab shell |

## Goal

Change a configuration file safely: preview, back up, apply, verify, and roll back.

## Scenario

Fifty hosts run the same application configuration. A setting must change on all of them, and the change must be reversible and auditable.

## Setup

```bash
mkdir -p ~/lab/m03s && cd ~/lab/m03s
printf '# app settings\nlisten = 127.0.0.1:8080\nworkers = 4\nloglevel = info\ntimeout = 30\n' > app.conf
cp app.conf app.conf.orig
```

## Tasks

1. Preview changing `workers = 4` to `workers = 8` without writing.
2. Apply the change with a backup suffix.
3. Comment out the `timeout` line by pattern, not by line number.
4. Prove the result with `diff` against the original.
5. Roll back and prove the file is identical to the original.
6. Write the one-liner you would run across many hosts, and explain how it avoids destroying files.

## Hints

<details>
<summary>Hint 1</summary>

`sed 's/.../.../' file` previews; `sed -i.bak` writes and keeps a backup.

</details>

<details>
<summary>Hint 2</summary>

Addressing by pattern: `sed -i '/^timeout/ s/^/# /' file`.

</details>

<details>
<summary>Hint 3</summary>

Rollback is copying the backup over the file, but check the diff first.

</details>

## Verification

```bash
grep -n 'workers\|timeout' app.conf
diff app.conf.orig app.conf
```

Expected: `workers = 8`, `# timeout = 30`, and a diff showing exactly two changed lines.

## Solution

```bash
sed 's/workers = 4/workers = 8/' app.conf                 # preview
sed -i.bak 's/workers = 4/workers = 8/' app.conf          # apply, keep .bak
sed -i '/^timeout/ s/^/# /' app.conf                      # comment out
diff app.conf.orig app.conf
cp app.conf.bak app.conf                                   # roll back the second change
```

For many hosts, run the preview first, then apply with `-i.bak`, and keep the backups until the change is verified. Never pipe a `sed -i` result into the same file.

## Cleanup

```bash
cd ~ && rm -rf ~/lab/m03s
```
