---
title: Directory services with LDAP and FreeIPA
module: 12
lesson: 14
difficulty: advanced
time: 30 minutes
prerequisites: [12-13]
---

# Directory services with LDAP and FreeIPA

| | |
|---|---|
| Difficulty | Advanced |
| Estimated time | 30 minutes |
| Prerequisites | Lesson 12.13 |

## What you will be able to do

- Explain entries, DNs and simple binds.
- Query a directory with `ldapsearch` and read the result codes.
- Decide between raw LDAP and an integrated stack.

## Why it matters

Directories centralise identity: one place for users, groups and policy. Done badly they become an outage dependency for every login; done well they remove the account sprawl that module 04 warned about.

## In plain language

A directory is a tree of entries addressed by a distinguished name. You bind as an identity and search the tree.

## Technically

Entries have object classes and attributes; the schema decides which are legal. `ldapsearch -x` is a simple bind (no SASL). `ldaps://` or StartTLS protects credentials. FreeIPA bundles LDAP with Kerberos, DNS and a CA, which is more stack but less assembly.

## Diagram

```mermaid
flowchart LR
    B[bind] --> S[search]
    S --> E[entries]
    D["dc=example,dc=com"] --> O["ou=people"]
    O --> U["uid=alice"]
```

Every entry has a DN that names its position in the tree.

## Commands

### The queries you will actually run

```bash
ldapsearch -x -H ldap://127.0.0.1 -b dc=example,dc=com '(uid=alice)' dn mail
ldapwhoami -x -H ldap://127.0.0.1
slapcat -n 0 2>/dev/null | head -3
```

Line by line: the first searches one attribute filter and returns only the DN and mail attribute, which is how you keep directory responses small; the second reports the identity you bound as; the third dumps the configuration database, useful when the server will not start.

**Not verified here:** `slapd` installs in the sandbox (`slapd 2.6.13`) but the service cannot be started in this container, and an `ldapsearch` attempt returned `Can't contact LDAP server (-1)`. Treat the commands above as the documented interface; practise them on the module 00 VM where `slapd` can run.

## Files and configuration

| Path | Purpose |
|---|---|
| `/etc/ldap/slapd.d/` | Configuration as LDIF |
| `/etc/ldap/schema/` | Schema definitions |
| `/var/lib/ldap/` | Database |
| `/etc/sssd/sssd.conf` | Client integration |
| `ipa-server-install` | FreeIPA setup |

## Guided walkthrough

1. On a VM, install and configure a base DN, then add one entry.

   ```bash
   sudo DEBIAN_FRONTEND=noninteractive apt install -y slapd ldap-utils
   ldapsearch -x -H ldapi:/// -b cn=config -s base dn
   ```

2. Bind and search.

   ```bash
   ldapwhoami -x -H ldap://127.0.0.1
   ldapsearch -x -H ldap://127.0.0.1 -b dc=example,dc=com '(objectClass=person)' cn
   ```

3. Add TLS and verify the certificate the server presents.

   ```bash
   echo | openssl s_client -connect 127.0.0.1:636 2>/dev/null | openssl x509 -noout -subject
   ```

4. Compare with FreeIPA: one installer, Kerberos, DNS and a CA, and a web UI.

## Common mistakes

### Binding anonymously and expecting results

Cause: it worked with an open directory.

Fix: configure an account for queries and bind with it, over TLS.

### Plain LDAP over the network

Cause: port 389 is traditional.

Fix: StartTLS or LDAPS; simple binds send credentials in clear.

### Schema edits in the wrong place

Cause: editing files under `slapd.d` by hand.

Fix: use `ldapadd`/`ldapmodify` against `cn=config`, or FreeIPA's tooling.

### Directory as a single point of failure

Cause: one server, no replica.

Fix: replicate, and keep a local account path for emergencies.

## Security notes

- Credentials in a simple bind are clear text unless TLS is used.
- Directory data is personal data: access control and audit are required.
- FreeIPA issues certificates and Kerberos tickets; compromising it compromises everything it manages.
- Keep a documented break-glass local account, and test it.

## Who uses this

- System administrators: central identity.
- DevOps engineers: SSO integration.
- Network engineers: device authentication.
- Security practitioners: identity as the control plane.
- Support staff: "cannot log in anywhere" incidents.

## Debian and RHEL differences

| Item | Debian family | RHEL family |
|---|---|---|
| LDAP server | `slapd` | `389-ds-base` |
| Client | `libnss-ldapd`, `sssd` | `sssd` |
| Integrated stack | FreeIPA packages | IdM (FreeIPA) |

## Exercises

**Beginner.** Explain what a DN identifies and give an example.

**Intermediate.** On a VM, bind and search for one entry, then restrict the attributes returned.

**Challenge.** Compare raw LDAP plus Kerberos with FreeIPA for a fifty-host estate, listing what you would have to build yourself.

## Knowledge check

1. What is a DN?
2. What does `ldapsearch -x` mean?
3. Which port and protocol protect credentials?
4. What does FreeIPA bundle?
5. Why keep a break-glass local account?

## Summary and further reading

A directory is a tree of entries addressed by DN, queried after binding. Raw LDAP gives control and assembly work; FreeIPA gives an integrated stack.

- `man 1 ldapsearch`, `man 5 slapd-config`
- FreeIPA documentation: <https://freeipa.readthedocs.io/en/latest/>

## Navigation

Previous: [A forward proxy with Squid](13-forward-proxy.md)
Next: [Troubleshooting services](15-troubleshooting-services.md)
Module: [Module 12 overview](README.md)
