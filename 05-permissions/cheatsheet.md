# Module 05 cheat sheet

One page for revision. Every command here is taught in module 05.

## Reading modes

```bash
ls -l          ls -ld dir          stat -c '%A %a %U:%G %n' f
namei -l /path/to/file             # modes of every component
```

## Changing modes

```bash
chmod 640 f            chmod u+x,g-w,o=r f
chmod 2775 dir         chmod 1777 shared        chmod 4755 bin
chmod u+s f            chmod g+s dir            chmod +t dir
chmod -R u+rwX,go+rX tree          # X: directories and already-executable files
```

## Ownership

```bash
chown alice:dev f      chown :dev f            chgrp dev f
chown -h user link     # the link, not the target
find /srv -xdev -exec chown app:app {} +
find / -xdev -nouser -print        # orphans
```

## Defaults

```bash
umask                  umask -S           umask 027
# 022 -> 644/755   027 -> 640/750   077 -> 600/700
```

## Special bits and what they do

```text
4 SUID  run as file owner        -rwsr-xr-x
2 SGID  run as file group; dir: inherit group   drwxrwsr-x
1 sticky  only owner may delete  drwxrwxrwt
```

## Auditing

```bash
find / -xdev -perm -4000 -type f            # SUID
find / -xdev -perm -2000 -type f            # SGID
find / -xdev -perm -0002 -type f            # world-writable
find / -xdev -type d -perm -0002 ! -perm -1000   # writable without sticky
sudo getcap -r / 2>/dev/null                # capabilities
```

## ACLs

```bash
getfacl -p f
setfacl -m u:bob:rw f
setfacl -m g:dev:rx f
setfacl -m m::rw f              # widen or narrow the mask
setfacl -x u:bob f              # remove one entry
setfacl -b f                    # remove all
setfacl -d -m g:dev:rwx dir     # defaults for new entries
findmnt -no OPTIONS -T /path    # acl support
```

## Attributes and capabilities

```bash
chattr +i f     chattr -i f     chattr +a f     lsattr f
findmnt -no FSTYPE -T /         # attributes need ext4/XFS/Btrfs
setcap cap_net_bind_service+ep bin
getcap bin                      getcap -r /
setcap -r bin
```
