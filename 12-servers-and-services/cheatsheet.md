# Module 12 cheat sheet

One page for revision. Every command here is taught in module 12.

## Service lifecycle

```bash
apt install PKG | dnf install PKG
systemctl enable --now UNIT     systemctl is-active UNIT      systemctl is-enabled UNIT
ss -tlnp                        journalctl -u UNIT -n 20
apt purge PKG                   dnf remove PKG
```

## nginx

```bash
nginx -t                nginx -T | grep 'configuration file'        nginx -s reload
# sites-available/lab  ->  sites-enabled/lab  (symlink)
curl -sSI http://host/ | grep -iE 'server|x-frame'
tail -1 /var/log/nginx/access.log; tail -1 /var/log/nginx/error.log
```

## Apache

```bash
apache2ctl configtest           apache2ctl -S          a2ensite lab; a2enmod headers
systemctl reload apache2        tail -1 /var/log/apache2/lab-access.log
```

## TLS

```bash
openssl req -new -newkey rsa:2048 -nodes -keyout k.pem -out c.csr -subj '/CN=name'
openssl req -x509 -key k.pem -in c.csr -days 30 -out c.pem
echo | openssl s_client -connect host:443 -servername host 2>/dev/null | grep -E 'subject=|Protocol'
openssl x509 -noout -enddate -in c.pem          certbot renew --dry-run
```

## Reverse proxy

```text
upstream app { server 127.0.0.1:9000; server 127.0.0.1:9001; }
proxy_pass http://app;   proxy_next_upstream error timeout;
proxy_set_header Host $host;  proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
```

## DNS and DHCP

```bash
named-checkzone ZONE FILE       named-checkconf       rndc reload
dig @SERVER NAME A +short       dig @SERVER ZONE AXFR
dhcpd -t -cf /etc/dhcp/dhcpd.conf
```

## Databases

```bash
su postgres -c "psql -tAc 'select version()'"       pg_dump -d DB -f out.sql
su postgres -c "psql -d DB -f out.sql"
mariadb -e "SHOW GRANTS FOR 'app'@'localhost';"      mariadb-dump DB > out.sql
grep -E '^bind-address' /etc/mysql/mariadb.conf.d/50-server.cnf
```

## Time and proxy

```bash
chronyd -Q 'pool pool.ntp.org iburst'    chronyc sources -v    chronyc tracking
squid -k parse        squid -z        curl -x http://127.0.0.1:3128 http://example.com/
tail -1 /var/log/squid/access.log
```

## Directory

```bash
ldapsearch -x -H ldap://HOST -b dc=example,dc=com '(uid=alice)' dn mail
ldapwhoami -x -H ldap://HOST
```
