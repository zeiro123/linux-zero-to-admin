# Module 03 cheat sheet

One page for revision. Every command here is taught in module 03.

## Reading

```bash
cat f            cat -n f        cat -A f
less f           less +F f
head -20 f       tail -20 f      tail -f f      tail -F f
nl -ba f         tac f
```

## Output

```bash
printf '%-10s %5d\n' name 42
printf '%s\n' "$var"          # never printf "$var"
echo -n "no newline"; echo
```

## Streams and redirection

```bash
cmd > out 2> err
cmd > out 2>&1
cmd &> out
cmd 2>/dev/null
cmd < input
{ cmd1; cmd2; } > out
set -C                          # noclobber
```

## Pipes

```bash
awk '{print $1}' log | sort | uniq -c | sort -rn | head
set -o pipefail
echo "${PIPESTATUS[@]}"
```

## Here documents

```bash
cat <<EOF
expanded $HOME
EOF
cat <<'EOF'
literal $HOME
EOF
tr a-z A-Z <<< 'one line'
```

## tee and xargs

```bash
cmd | tee file | next
cmd | tee -a file
find . -name '*.txt' -print0 | xargs -0 ls -l
printf 'a b\n' | xargs -n1 echo
printf '' | xargs -r echo
```

## grep

```bash
grep -c pattern f       grep -n pattern f     grep -v pattern f
grep -i pattern f       grep -r pattern dir   grep -l pattern *
grep -E 'a|b' f         grep -q pattern f
grep -A2 -B2 pattern f
```

## sed

```bash
sed -n '2,3p' f
sed 's/a/b/g' f
sed -i.bak 's/a/b/g' f
sed '/^#/d' f
sed -E 's/([0-9]{4})-([0-9]{2})/\2\/\1/' f
```

## awk

```bash
awk -F, '{print $2, $3}' f
awk -F, '$4 == "true" {print $2}' f
awk '{sum += $10} END {print sum, NR}' f
awk 'NR > 1 {printf "%-8s %s\n", $2, $3}' f
```

## Columns, order, counts

```bash
cut -d, -f2,4 f
sort        sort -n        sort -rn        sort -u        sort -k2,2n
uniq -c
tr -s ' '   tr a-z A-Z
wc -l -w -c f
diff -u old new
comm sorted1 sorted2
```

## Editors

```bash
nano f                 # Ctrl-O save, Ctrl-X exit, Ctrl-W search
vim f                  # i insert, Esc normal, :wq save, :q! discard
```

vim: `dd` delete line, `yy` yank, `p` paste, `u` undo, `/pat` search, `:%s/a/b/gc` replace with confirm, `gg`/`G` top/bottom, `:set number`.
