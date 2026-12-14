# Module 10 cheat sheet

One page for revision. Every command here is taught in module 10.

## Keys

```bash
ssh-keygen -t ed25519 -a 100 -C "me@host" -f ~/.ssh/id_ed25519
ssh-keygen -l -f ~/.ssh/id_ed25519.pub        # fingerprint
ssh-copy-id -i ~/.ssh/id_ed25519.pub user@host
ssh-keygen -F host            ssh-keygen -R host
eval "$(ssh-agent -s)"; ssh-add ~/.ssh/id_ed25519; ssh-add -l
chmod 700 ~/.ssh; chmod 600 ~/.ssh/authorized_keys
```

## Client

```bash
ssh -vv host                 ssh -G host            ssh -Q kex
ssh -o PreferredAuthentications=publickey host
ssh-keyscan -t ed25519 host
ssh -J bastion internal-host
```

```text
Host lab
    HostName 127.0.0.1
    Port 2222
    User root
    IdentityFile ~/.ssh/id_ed25519
    ServerAliveInterval 30
    ServerAliveCountMax 3
    ProxyJump bastion
    ExitOnForwardFailure yes
```

## Server

```bash
sudo sshd -t                 sudo sshd -T
sudo systemctl reload ssh    journalctl -u ssh -n 20
# /etc/ssh/sshd_config.d/10-hardening.conf
#   PasswordAuthentication no
#   PermitRootLogin prohibit-password
#   AllowGroups admins
#   MaxAuthTries 3
```

## Copying

```bash
scp -P 2222 file user@host:/path/       scp -rp dir user@host:/path/
printf 'put f /tmp/f\nls -l /tmp/f\nbye\n' | sftp -b - user@host
rsync -a --stats src/ dst/              rsync -av --delete --dry-run src/ dst/
rsync -a --exclude 'cache/' src/ dst/   rsync -a --link-dest=/backup/prev src/ /backup/today/
```

## Tunnels

```bash
ssh -f -N -L 8081:127.0.0.1:9000 host      # local
ssh -f -N -R 9090:127.0.0.1:9000 host      # remote
ssh -f -N -D 1080 host                     # SOCKS
curl --socks5 127.0.0.1:1080 http://target/
pkill -f 'ssh -f -N'
```

## Sessions

```bash
tmux new -s work             tmux new-session -d -s job 'cmd'
tmux ls                      tmux attach -t work
tmux capture-pane -t job -p  tmux has-session -t job
tmux kill-session -t job
# prefix Ctrl-b: d detach, c new window, n/p next/prev, % split, " split down, [ copy mode
```
