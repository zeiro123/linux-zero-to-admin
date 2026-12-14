# Lab 05: Break DNS and find the failure

| | |
|---|---|
| Module | 09 |
| Time | 25 minutes |
| Environment | VM or container |

## Goal

Break name resolution three different ways and diagnose each from evidence.

## Tasks

For each break, record the symptom, the command that isolates it, and the fix.

1. Point `resolv.conf` at an address that has no resolver.
2. Remove all nameservers.
3. Add an `/etc/hosts` entry that shadows a real name.
4. For each, use `getent hosts`, `dig` and `ping` and explain the differences.

## Hints

<details>
<summary>Hint 1</summary>

Back up the file first: it may be managed, and you will want to restore it.

</details>

<details>
<summary>Hint 2</summary>

`getent hosts` follows nsswitch; `dig` talks to a resolver directly.

</details>

<details>
<summary>Hint 3</summary>

A hosts entry wins before DNS, so `dig` and `getent` disagree.

</details>

## Verification

```bash
cp /etc/resolv.conf /tmp/resolv.bak
sudo sh -c 'echo "nameserver 203.0.113.1" > /etc/resolv.conf'
getent hosts example.com; dig +short +time=2 example.com
sudo cp /tmp/resolv.bak /etc/resolv.conf
getent hosts example.com
```

Expected: with the broken resolver `getent` and `dig` both fail or time out; after restoring, both answer. In the hosts case, `getent` returns the fake address while `dig` returns the real one.

## Solution

```bash
cp /etc/resolv.conf /tmp/resolv.bak

# 1. unreachable resolver
sudo sh -c 'echo "nameserver 203.0.113.1" > /etc/resolv.conf'
getent hosts example.com || echo "getent failed"
dig +short +time=2 +tries=1 example.com || echo "dig failed"
sudo cp /tmp/resolv.bak /etc/resolv.conf

# 2. no nameserver
sudo sh -c 'printf "# empty
" > /etc/resolv.conf'
getent hosts example.com || echo "getent failed: no resolver"
sudo cp /tmp/resolv.bak /etc/resolv.conf

# 3. hosts override
echo '203.0.113.99 example.com' | sudo tee -a /etc/hosts
getent hosts example.com
dig +short example.com | head -2
sudo sed -i '\|203.0.113.99 example.com|d' /etc/hosts
```

The third case is the one that matters: `getent` and the application see `203.0.113.99` while `dig` sees the real address, which proves resolution order rather than a network fault.

## Cleanup

```bash
sudo cp /tmp/resolv.bak /etc/resolv.conf; sudo sed -i '\|203.0.113.99|d' /etc/hosts; rm -f /tmp/resolv.bak
```
