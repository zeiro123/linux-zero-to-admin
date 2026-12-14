# Lab 02: Add a repository and its key safely

| | |
|---|---|
| Module | 07 |
| Time | 35 minutes |
| Environment | Disposable VM, network access |

## Goal

Add a third-party repository with a key scoped to it, prove the scoping works, then disable and remove it cleanly.

## Scenario

A vendor requires its own repository. Security has asked that the key not be trusted globally, that the repository not be able to override distribution packages, and that removal be demonstrable.

## Tasks

1. Create a keyring directory and fetch a key into a file, not into a shell.
2. Inspect the key before trusting it: fingerprint, user id, expiry.
3. Write a deb822 `.sources` entry with `Signed-By` pointing at that key, and a `Pin-Priority` below the distribution's.
4. Refresh and confirm the repository is listed and the pin holds.
5. Disable the repository with `Enabled: no` and prove it is no longer consulted.
6. Remove the entry and the key.

## Hints

<details>
<summary>Hint 1</summary>

`gpg --show-keys --with-fingerprint key.asc` prints the fingerprint without importing.

</details>

<details>
<summary>Hint 2</summary>

A `Pin-Priority` below 500 means the distribution wins on version conflicts; 100 means "only if nothing else provides it".

</details>

<details>
<summary>Hint 3</summary>

`apt-cache policy` shows per-repository priorities after `apt update`.

</details>

## Verification

```bash
sudo apt update 2>&1 | tail -3
apt-cache policy | grep -A1 -i vendor | head -6
sudo apt-cache policy some-package | head -8
```

Expected: the vendor repository appears with the priority you set, and a package available from both sources resolves to the distribution version.

## Solution

```bash
sudo install -d -m 0755 /etc/apt/keyrings
curl -fsSL https://vendor.example.invalid/key.asc -o /tmp/vendor.asc
gpg --show-keys --with-fingerprint /tmp/vendor.asc | head -5
sudo gpg --dearmor -o /etc/apt/keyrings/vendor.gpg /tmp/vendor.asc

sudo tee /etc/apt/sources.list.d/vendor.sources >/dev/null <<'EOF'
Types: deb
URIs: https://vendor.example.invalid/apt
Suites: stable
Components: main
Signed-By: /etc/apt/keyrings/vendor.gpg
EOF

sudo tee /etc/apt/preferences.d/vendor.pref >/dev/null <<'EOF'
Package: *
Pin: origin vendor.example.invalid
Pin-Priority: 100
EOF
```

The key is referenced only by that entry, and the pin makes the vendor repository a last resort. Removal is deleting both files and running `apt update`.

## Cleanup

```bash
sudo rm -f /etc/apt/sources.list.d/vendor.sources /etc/apt/preferences.d/vendor.pref /etc/apt/keyrings/vendor.gpg
sudo apt update
```
