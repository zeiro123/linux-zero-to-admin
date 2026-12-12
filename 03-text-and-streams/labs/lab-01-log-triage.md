# Lab 01: Triage a messy log file

| | |
|---|---|
| Module | 03 |
| Time | 40 minutes |
| Environment | Any lab shell |

## Goal

Answer six operational questions about a log with pipelines, without opening an editor.

## Scenario

A web server log arrives with no documentation. You have ten minutes before a call and six questions: how many requests, which client is loudest, how many failures, which paths fail, what is the busiest minute, and what is the total bytes served.

## Setup

```bash
mkdir -p ~/lab/m03 && cd ~/lab/m03
cat > access.log <<'EOF'
203.0.113.10 - - [12/Dec/2026:08:01:11 +0200] "GET /index.html HTTP/1.1" 200 1043
198.51.100.7 - - [12/Dec/2026:08:02:44 +0200] "POST /login HTTP/1.1" 401 512
203.0.113.10 - - [12/Dec/2026:08:03:02 +0200] "GET /pricing HTTP/1.1" 200 2210
192.0.2.55 - - [12/Dec/2026:08:04:19 +0200] "GET /admin HTTP/1.1" 403 287
203.0.113.10 - - [12/Dec/2026:08:05:55 +0200] "GET /missing HTTP/1.1" 404 153
198.51.100.7 - - [12/Dec/2026:08:06:10 +0200] "POST /login HTTP/1.1" 200 640
EOF
```

## Tasks

1. Count the requests.
2. Show the top client address and its count.
3. Count responses that are not 200.
4. List the paths of failed requests.
5. Extract the minute of each request and find the busiest one.
6. Sum the bytes served.

## Hints

<details>
<summary>Hint 1</summary>

Field 1 is the address, field 10 is the byte count. `awk` prints either.

</details>

<details>
<summary>Hint 2</summary>

For paths, the request is inside quotes: field 7 is the method and path together in this format.

</details>

<details>
<summary>Hint 3</summary>

Minutes come from field 4; `cut -c14-18` on it gives `08:01` for this fixed-width timestamp.

</details>

## Verification

```bash
wc -l < access.log
awk '{print $1}' access.log | sort | uniq -c | sort -rn | head -1
awk '$9 != 200' access.log | wc -l
```

Expected: 6 requests, `3 203.0.113.10`, and 3 non-200 responses.

## Solution

```bash
wc -l < access.log
awk '{print $1}' access.log | sort | uniq -c | sort -rn
awk '$9 != 200 {print $7, $9}' access.log
awk '{print $4}' access.log | cut -c2-18 | sort | uniq -c
awk '{sum += $10} END {print sum}' access.log
```

The byte total is 4845. The busiest minute is `12/Dec/2026:08`, since every entry falls inside it; a real log would need a finer cut.

## Cleanup

```bash
cd ~ && rm -rf ~/lab/m03
```
