# Lab 02: Sync a tree with rsync and verify it

| | |
|---|---|
| Module | 10 |
| Time | 30 minutes |
| Environment | Any Linux host, locally or over SSH |

## Goal

Sync a tree, prove the second run transfers almost nothing, and delete safely.

## Tasks

1. Create a source tree with files, a subdirectory and a file to exclude.
2. Sync it to a destination and record `Total bytes sent`.
3. Sync again and show the second figure is far smaller.
4. Add a file to the source, delete one, and predict the result with `--dry-run -v --delete`.
5. Apply it.
6. Exclude a directory and prove it is neither copied nor deleted.
7. Build a `--link-dest` snapshot and show the space saved.

## Hints

<details>
<summary>Hint 1</summary>

`--stats` prints `Total bytes sent`, which is the only honest measure of a sync.

</details>

<details>
<summary>Hint 2</summary>

A trailing slash on the source copies contents; without it, the directory itself.

</details>

<details>
<summary>Hint 3</summary>

`--link-dest` hard-links unchanged files from a reference tree.

</details>

## Verification

```bash
rsync -a --stats src/ dst/ | grep 'Total bytes sent'
rsync -a --stats src/ dst/ | grep 'Total bytes sent'
diff -r src dst && echo "identical"
du -sh /backup/base /backup/snap1
```

Expected: a large first transfer, a tiny second one, `identical`, and a snapshot far smaller than a full copy.

## Solution

```bash
mkdir -p src/sub src/cache dst
echo a > src/a.txt; echo b > src/sub/b.txt; echo junk > src/cache/junk.bin
rsync -a --stats --exclude 'cache/' src/ dst/ | grep 'Total bytes sent'
rsync -a --stats --exclude 'cache/' src/ dst/ | grep 'Total bytes sent'
echo new > src/c.txt; rm -f dst/a.txt 2>/dev/null; echo stale > dst/stale.txt
rsync -av --delete --exclude 'cache/' --dry-run src/ dst/
rsync -av --delete --exclude 'cache/' src/ dst/
ls dst; find dst -name 'junk.bin'
mkdir -p /backup/base /backup/snap1
rsync -a src/ /backup/base/
rsync -a --link-dest=/backup/base src/ /backup/snap1/
du -sh /backup/base /backup/snap1
```

## Cleanup

```bash
rm -rf src dst /backup
```
