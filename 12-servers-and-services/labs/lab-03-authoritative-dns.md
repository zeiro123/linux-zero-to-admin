# Lab 03: Run an authoritative DNS server

| | |
|---|---|
| Module | 12 |
| Time | 35 minutes |
| Environment | VM with BIND |

## Goal

Serve a zone, prove authoritative answers, change a record with a serial increment, and prove transfers are refused.

## Tasks

1. Write a zone with SOA, NS, two A records and an MX.
2. Validate with `named-checkzone` and `named-checkconf`.
3. Query the records with `dig @server`.
4. Change an A record, increment the serial, reload, and prove the new answer.
5. Prove AXFR is refused.
6. Explain what a secondary would do if the serial were not incremented.

## Hints

<details>
<summary>Hint 1</summary>

Names in zone files need a trailing dot to be absolute.

</details>

<details>
<summary>Hint 2</summary>

`allow-transfer { none; };` produces `; Transfer failed.` on AXFR.

</details>

<details>
<summary>Hint 3</summary>

`rndc reload` applies changes without a restart.

</details>

## Verification

```bash
named-checkzone lab.local /etc/bind/db.lab.local
dig @127.0.0.1 www.lab.local A +short
dig @127.0.0.1 lab.local MX +short
dig @127.0.0.1 lab.local AXFR | grep -E 'Transfer failed|XFR size'
```

Expected: `loaded serial`, the address, the MX target, and a refused transfer.

## Solution

```bash
sudo tee /etc/bind/db.lab.local >/dev/null <<'EOF'
$TTL 300
@   IN  SOA ns1.lab.local. hostmaster.lab.local. (2026121401 3600 900 604800 300)
@   IN  NS  ns1.lab.local.
ns1 IN  A   127.0.0.1
www IN  A   10.0.1.10
@   IN  MX  10 mail.lab.local.
EOF
sudo tee /etc/bind/named.conf.local >/dev/null <<'EOF'
zone "lab.local" {
    type master;
    file "/etc/bind/db.lab.local";
    allow-transfer { none; };
};
EOF
sudo named-checkzone lab.local /etc/bind/db.lab.local && sudo named-checkconf
sudo systemctl reload named 2>/dev/null || sudo rndc reload
dig @127.0.0.1 www.lab.local +short
```

## Cleanup

```bash
sudo rm -f /etc/bind/db.lab.local; sudo sed -i '/lab.local/,+4d' /etc/bind/named.conf.local 2>/dev/null; sudo rndc reload 2>/dev/null
```
