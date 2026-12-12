# One disposable cloud instance

A cloud instance is useful when the host cannot run virtual machines. Treat it as expensive and public until proven otherwise.

## Cost controls, in this order

1. Create a billing alert before creating the instance. A low threshold, for example one currency unit, is enough to notice a mistake.
2. Choose the smallest instance type that runs your distribution, and the free tier if your account has one.
3. Use the provider's default firewall to deny all inbound traffic except SSH from your own address.
4. Tag the instance with an expiry date in its name or tags, for example `lzta-expires-2026-12-20`.
5. Destroy, do not stop, when finished. Stopped instances usually still bill for disk.

## Access

Key-based SSH only. Do not enable password authentication on a public address.

```bash
ssh -i ~/.ssh/lab_key user@203.0.113.10
```

The address above is from the documentation range reserved for examples; substitute your own.

## Hardening the first hour

- Update the system before installing anything.
- Create a non-root user with sudo, then disable root login over SSH.
- Enable the provider firewall and confirm which ports are open.
- Install nothing else until you know why you need it.

Lesson 10.04 covers the sshd settings; lesson 13.04 covers the baseline.
