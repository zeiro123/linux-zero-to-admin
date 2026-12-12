# Module 04 cheat sheet

One page for revision. Every command here is taught in module 04.

## Identity

```bash
id                     id -u        id -g        id -G
id -un                 id -Gn
whoami                 logname
getent passwd user     getent group name
```

## Accounts

```bash
useradd -m -u 2101 -g dev -s /bin/bash -c "Name" alice
adduser alice                       # Debian interactive wrapper
usermod -aG sudo alice              # append groups
usermod -g dev alice                # change primary
usermod -s /bin/bash alice
usermod -L alice                    # lock
userdel -r alice                    # remove home too
getent passwd alice
awk -F: '{print $1, $3, $7}' /etc/passwd
```

## Groups

```bash
groupadd -g 2100 dev
groupdel dev
gpasswd -a alice dev
gpasswd -d alice dev
getent group dev
awk -F: '$4 == "" {print $1}' /etc/group
```

## Passwords and ageing

```bash
passwd                              # change your own
sudo passwd alice
sudo passwd -l alice                # lock
sudo passwd -u alice                # unlock
sudo passwd -S alice                # status line
sudo chage -l alice
sudo chage -M 90 -W 7 alice
sudo chage -d 0 alice               # force change
sudo chage -E 2026-12-31 alice      # account expiry
sudo chage -E -1 alice              # remove expiry
```

## sudo

```bash
sudo -l                             # your rights
sudo -l -U alice                    # another user's rights
sudo -n cmd                         # never prompt
sudo -i                             # root login shell
sudo -u alice cmd
sudo visudo                         # edit safely
sudo visudo -c                      # syntax check
# /etc/sudoers.d/90-name, mode 440
# alice ALL=(root) NOPASSWD: /usr/bin/systemctl restart nginx
```

## su

```bash
su - alice                          # login shell
su alice                            # keep environment
su - alice -c 'id; pwd'
```

## PAM

```bash
ls /etc/pam.d
grep -v '^#' /etc/pam.d/common-auth | grep .
grep -v '^#' /etc/pam.d/common-account | grep .
# required, requisite, sufficient, optional, [success=N ...]
```

## Audit

```bash
awk -F: '$3 == 0 {print $1}' /etc/passwd
sudo awk -F: '$2 == "" {print $1}' /etc/shadow
awk -F: '{print $3}' /etc/passwd | sort | uniq -d
awk -F: '{print $3}' /etc/group | sort | uniq -d
awk -F: '$7 !~ /nologin|false/ {print $1, $7}' /etc/passwd
getent group sudo 2>/dev/null || getent group wheel
last -n 10          who          lastb
```
