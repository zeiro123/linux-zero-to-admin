# Lab 01: Set up key-based login and disable passwords

| | |
|---|---|
| Module | 10 |
| Time | 30 minutes |
| Environment | Two VMs, or one VM you can SSH into twice |

## Goal

Replace password login with keys, prove it works, then disable passwords without locking yourself out.

## Tasks

1. Generate an Ed25519 key with a passphrase.
2. Install the public key with `ssh-copy-id`.
3. Prove the login uses the key, not a password.
4. Add the key to `ssh-agent` and confirm the passphrase is asked once.
5. On the server, disable password authentication through a drop-in.
6. Validate with `sshd -t`, reload, and confirm from a second session before closing the first.
7. Prove a password attempt is now refused.

## Hints

<details>
<summary>Hint 1</summary>

`ssh -o PreferredAuthentications=publickey` proves which method succeeded.

</details>

<details>
<summary>Hint 2</summary>

`sshd -T | grep passwordauth` shows the effective value, not the file.

</details>

<details>
<summary>Hint 3</summary>

Keep your first session open until a second one authenticates successfully.

</details>

## Verification

```bash
ssh -o PreferredAuthentications=publickey user@HOST 'id -un'
ssh -o PreferredAuthentications=password -o PubkeyAuthentication=no user@HOST true; echo "password-exit=$?"
sudo sshd -T | grep -E 'passwordauthentication|pubkeyauthentication'
```

Expected: the key login succeeds; the password attempt fails with `Permission denied`; the effective configuration shows passwords off.

## Solution

```bash
ssh-keygen -t ed25519 -a 100 -C "lab@$(hostname)" -f ~/.ssh/lab_ed25519
ssh-copy-id -i ~/.ssh/lab_ed25519.pub user@HOST
eval "$(ssh-agent -s)"; ssh-add ~/.ssh/lab_ed25519
ssh -i ~/.ssh/lab_ed25519 user@HOST 'id -un'
# on the server
sudo tee /etc/ssh/sshd_config.d/10-lab-keys.conf >/dev/null <<'EOF'
PasswordAuthentication no
PubkeyAuthentication yes
EOF
sudo sshd -t && sudo systemctl reload ssh
sudo sshd -T | grep -E 'passwordauthentication|pubkeyauthentication'
```

## Cleanup

```bash
sudo rm -f /etc/ssh/sshd_config.d/10-lab-keys.conf; sudo sshd -t && sudo systemctl reload ssh
```

Re-enable passwords only if your lab depends on them; on a real host, leaving them disabled is the intended end state.
