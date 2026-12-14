---
title: Samba
module: 08
lesson: 11
difficulty: intermediate
time: 30 minutes
prerequisites: [08-10]
---

# Samba

| | |
|---|---|
| Difficulty | Intermediate |
| Estimated time | 30 minutes |
| Prerequisites | Lesson 08.10 |

## What you will be able to do

- Share a directory over SMB to Linux and Windows clients.
- Read the `smb.conf` sections that matter.
- Explain how Samba accounts relate to Linux accounts.
- Diagnose a permission failure that looks like a Samba problem.

## Why it matters

Samba is the bridge to Windows: file shares, domain membership and printing. When it fails, the error appears on the Windows client and the cause is usually Unix permissions on the server.

## In plain language

Samba speaks SMB. It keeps its own user database for passwords, but file access is decided by the Linux account of the same name.

Two permission systems, one share.

## Technically

Configuration lives in `/etc/samba/smb.conf`, with `[global]` and one section per share. Key directives: `path`, `browseable`, `read only`, `valid users`, `write list`, `create mask`, `directory mask`, `force group`.

Samba users must exist as Linux users; `smbpasswd -a` adds the SMB password. `testparm` validates the configuration and is the first diagnostic.

## Diagram

```mermaid
flowchart LR
    W[Windows client] --> S[smbd]
    S --> A{SMB password ok?}
    A -->|yes| L[Linux account and group]
    L --> P{Unix permissions}
    P -->|allow| F[File access]
```

Authentication is Samba's; authorisation is the filesystem's.

## Commands

### A share

```ini
[shared]
   path = /srv/shared
   browseable = yes
   read only = no
   valid users = @staff
   create mask = 0660
   directory mask = 2770
   force group = staff
```

Line by line: `valid users = @staff` restricts to a Linux group; `create mask` and `directory mask` set the modes new files and directories receive, and `2770` includes SGID so the group is inherited; `force group` makes the group predictable regardless of the creator's primary group.

### Validating

```bash
testparm -s
smbclient -L localhost -N
sudo pdbedit -L
```

Line by line: `testparm` prints the effective configuration after defaults and reports syntax errors; `smbclient -L` lists shares; `pdbedit -L` lists Samba accounts.

## Files and configuration

| Path | Purpose |
|---|---|
| `/etc/samba/smb.conf` | Configuration |
| `/var/lib/samba/private/` | Password database |
| `/var/log/samba/` | Per-client logs |
| `smbpasswd` | Manage SMB passwords |
| `pdbedit` | Account database tool |

## Guided walkthrough

Not executed here: the sandbox has no Samba. These steps are for two VMs.

1. Create the Linux side.

   ```bash
   sudo groupadd -f staff; sudo useradd -m -G staff alice 2>/dev/null
   sudo mkdir -p /srv/shared; sudo chgrp staff /srv/shared; sudo chmod 2770 /srv/shared
   ```

2. Add the SMB account.

   ```bash
   sudo smbpasswd -a alice; sudo pdbedit -L
   ```

3. Add the share and validate.

   ```bash
   sudo tee -a /etc/samba/smb.conf >/dev/null <<'EOF'
   [shared]
      path = /srv/shared
      read only = no
      valid users = @staff
      create mask = 0660
      directory mask = 2770
      force group = staff
   EOF
   sudo testparm -s | tail -8
   ```

4. Restart and test locally.

   ```bash
   sudo systemctl restart smbd
   smbclient //localhost/shared -U alice -c 'ls'
   ```

## Common mistakes

### Windows says access denied, Linux says the file exists

Cause: the Linux mode or group does not permit the mapped account.

Fix: check with `ls -ln` and `id alice` on the server; Samba obeys Unix permissions.

### New files unreadable by the group

Cause: default masks drop group write.

Fix: `create mask = 0660` and `directory mask = 2770`.

### `testparm` passes but clients cannot connect

Cause: firewall, or `smbd` not running.

Fix: check the service and ports 445 and 139.

### Samba password out of step with the Linux password

Cause: they are separate databases.

Fix: `smbpasswd` after a Linux password change, or use a domain setup.

## Security notes

- SMBv1 must stay disabled; it is unauthenticated in practice and widely exploited.
- `valid users` and `hosts allow` are the two restrictions worth setting on every share.
- Samba exposes file contents over the network unencrypted unless signing or SMB3 encryption is on.
- An SMB account with a weak password is a network-wide entry point; enforce complexity at the Samba level.

## Who uses this

- System administrators: mixed Windows and Linux estates.
- DevOps engineers: shares for build artifacts.
- Network engineers: file services on appliances.
- Security practitioners: SMB is a top lateral movement protocol.
- Support staff: "the share will not open" splits into Samba and permission halves.

## Debian and RHEL differences

| Item | Debian family | RHEL family |
|---|---|---|
| Package | `samba` | `samba` |
| Service | `smbd` | `smb` |
| Firewall | `samba` | `samba` |

## Exercises

**Beginner.** Name the two permission systems involved in a Samba share.

**Intermediate.** Write a share definition where a group can write and new files stay group-writable.

**Challenge.** Design a share for five users across Windows and Linux where each user's files are private by default and a shared folder is writable by all, and state where the permissions are enforced.

## Knowledge check

1. What does Samba keep separately from Linux?
2. What does `valid users` restrict?
3. What does `directory mask = 2770` include?
4. What validates the configuration?
5. Why is SMBv1 disabled?

## Summary and further reading

Samba authenticates with its own password database and authorises with Unix permissions. Set masks deliberately, restrict by group, validate with `testparm`, and keep SMBv1 off.

- `man 5 smb.conf`, `man 8 smbd`, `man 8 smbpasswd`
- `man 8 testparm`

## Navigation

Previous: [NFS](10-nfs.md)
Next: [iSCSI](12-iscsi.md)
Module: [Module 08 overview](README.md)
