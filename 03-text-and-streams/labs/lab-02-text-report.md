# Lab 02: Build a report with pipes only

| | |
|---|---|
| Module | 03 |
| Time | 40 minutes |
| Environment | Any lab shell |

## Goal

Produce a formatted table from a CSV using only `cut`, `sort`, `awk` and `printf`, and make it reproducible.

## Scenario

A manager wants a count of users per role, sorted by count, aligned in columns, suitable for pasting into an email. No spreadsheets, no scripts with dependencies.

## Setup

```bash
mkdir -p ~/lab/m03r && cd ~/lab/m03r
cat > users.csv <<'EOF'
id,name,role,active
1,adams,sysadmin,true
2,bello,dev,true
3,chen,support,false
4,dube,security,true
5,evans,dev,true
EOF
```

## Tasks

1. Produce counts per role, sorted descending.
2. Format the output as two aligned columns with a header.
3. Add a total line.
4. Make the whole report a single pipeline, with no temporary files.
5. Explain which field you skipped and why.

## Hints

<details>
<summary>Hint 1</summary>

`awk -F, 'NR > 1 {print $3}'` skips the header and prints the role.

</details>

<details>
<summary>Hint 2</summary>

`sort | uniq -c | sort -rn` gives counts; `awk` formats them with `printf`.

</details>

<details>
<summary>Hint 3</summary>

A total can come from a second `awk` at the end, or from `BEGIN`/`END` in the same program with counters.

</details>

## Verification

```bash
awk -F, 'NR > 1 {print $3}' users.csv | sort | uniq -c | sort -rn
```

Expected: `dev` twice, then the three single roles.

## Solution

```bash
{ printf '%-10s %5s\n' ROLE COUNT
  awk -F, 'NR > 1 {print $3}' users.csv | sort | uniq -c | sort -rn |
    awk '{printf "%-10s %5d\n", $2, $1}'
} | tee report.txt
```

The header uses the same widths as the rows, which is what makes the columns line up. `tee` keeps a copy for the email without a second run.

## Cleanup

```bash
cd ~ && rm -rf ~/lab/m03r
```
