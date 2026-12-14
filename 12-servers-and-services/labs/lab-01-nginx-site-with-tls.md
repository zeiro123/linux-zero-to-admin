# Lab 01: Serve a site over TLS with nginx

| | |
|---|---|
| Module | 12 |
| Time | 35 minutes |
| Environment | VM or container with nginx |

## Goal

Serve a static site over TLS with security headers, and prove the certificate and headers from the client side.

## Tasks

1. Create a site on port 8443 with a self-signed certificate.
2. Add `X-Frame-Options` and `X-Content-Type-Options` with `always`.
3. Validate, reload, and fetch with `curl -k`.
4. Prove the headers appear on a 404 as well as a 200.
5. Inspect the certificate with `openssl s_client -servername`.
6. Redirect port 80 to 443 in the same configuration.

## Hints

<details>
<summary>Hint 1</summary>

`openssl req -x509 -newkey rsa:2048 -nodes -keyout k.pem -out c.pem -days 30 -subj '/CN=lab.local'`

</details>

<details>
<summary>Hint 2</summary>

`add_header ... always` applies to error responses too.

</details>

<details>
<summary>Hint 3</summary>

`nginx -T | grep -c 'configuration file'` shows what is loaded.

</details>

## Verification

```bash
nginx -t
curl -sSk -o /dev/null -w 'tls=%{http_code}\n' https://127.0.0.1:8443/
curl -sSkI https://127.0.0.1:8443/missing | grep -iE 'HTTP/|x-frame'
echo | openssl s_client -connect 127.0.0.1:8443 -servername lab.local 2>/dev/null | grep -E 'subject=|Protocol'
```

Expected: 200 on the index, 404 with the headers still present, and a TLS 1.3 handshake showing the lab certificate.

## Solution

```bash
sudo openssl req -x509 -newkey rsa:2048 -nodes -keyout /etc/ssl/private/lab.key \
  -out /etc/ssl/certs/lab.crt -days 30 -subj '/CN=lab.local'
sudo tee /etc/nginx/sites-available/lab-tls >/dev/null <<'EOF'
server {
    listen 8443 ssl;
    server_name lab.local;
    ssl_certificate /etc/ssl/certs/lab.crt;
    ssl_certificate_key /etc/ssl/private/lab.key;
    root /srv/www/lab;
    add_header X-Frame-Options DENY always;
    add_header X-Content-Type-Options nosniff always;
}
server {
    listen 80;
    server_name lab.local;
    return 301 https://$host:8443$request_uri;
}
EOF
sudo ln -sf /etc/nginx/sites-available/lab-tls /etc/nginx/sites-enabled/
sudo nginx -t && sudo nginx -s reload
```

## Cleanup

```bash
sudo rm -f /etc/nginx/sites-enabled/lab-tls /etc/nginx/sites-available/lab-tls /etc/ssl/certs/lab.crt /etc/ssl/private/lab.key; sudo nginx -s reload
```
