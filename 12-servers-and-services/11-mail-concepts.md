---
title: Mail concepts
module: 12
lesson: 11
difficulty: intermediate
time: 25 minutes
prerequisites: [12-10]
---

# Mail concepts

| | |
|---|---|
| Difficulty | Intermediate |
| Estimated time | 25 minutes |
| Prerequisites | Lesson 12.10 |

## What you will be able to do

- Name the components of a mail system and what each does.
- Explain SPF, DKIM and DMARC and which problem each solves.
- Decide whether to run a mail server or relay through a provider.

## Why it matters

Mail is the one service where being technically correct is not enough: deliverability depends on DNS records, reputation and feedback loops. Most teams that run their own MTA badly would be better served by relaying.

## In plain language

An MTA moves mail between servers, an MDA delivers it to a mailbox, an MUA is the client. SPF says which servers may send for a domain, DKIM signs messages, DMARC tells receivers what to do when either fails.

## Technically

SMTP is store-and-forward: a queue means a temporary failure can be retried. Records: `v=spf1` as a TXT record, `selector._domainkey` for DKIM public keys, `_dmarc` for policy (`none`, `quarantine`, `reject`) and reporting addresses.

## Diagram

```mermaid
flowchart LR
    MUA --> MSA[submission] --> MTA
    MTA -->|SMTP| R[remote MTA]
    R --> MDA --> MB[mailbox]
    DNS[DNS: SPF, DKIM, DMARC] -.-> R
```

The receiving side decides based on DNS, reputation and the message itself.

## Commands

### Inspecting what a domain publishes

```bash
dig +short TXT example.com | head -3
dig +short TXT _dmarc.example.com
dig +short TXT default._domainkey.example.com | cut -c1-60
```

Line by line: these three queries are the first thing to check when mail from a domain is rejected. Absent records explain a rejection without any server-side investigation.

## Files and configuration

| Path | Purpose |
|---|---|
| `/etc/postfix/main.cf` | MTA configuration |
| `/etc/opendkim/` | DKIM keys and signing table |
| `/var/spool/postfix/` | Queue |
| `/var/log/mail.log` | Delivery log |

## Guided walkthrough

1. Check a domain's published policy.

   ```bash
   for r in example.com _dmarc.example.com; do echo "== $r"; dig +short TXT $r | head -2; done
   ```

2. Read your own server's queue, if it runs a MTA.

   ```bash
   mailq 2>/dev/null | tail -3 || echo "no MTA installed here"
   ```

3. Inspect a message's authentication results in a mailbox.

   ```text
   Authentication-Results: mx.example; spf=pass; dkim=pass; dmarc=pass
   ```

4. Decide the relay design: submission authenticated over TLS to a provider, with SPF and DKIM aligned to your domain.

## Common mistakes

### Running an MTA on a residential or cloud IP with no PTR

Cause: SMTP works in testing.

Fix: reverse DNS, reputation and blocks decide delivery. Relay through a provider instead.

### SPF with too many DNS lookups

Cause: long include chains.

Fix: the limit is ten lookups; exceeding it is a permanent error.

### DKIM key rotated without publishing the new selector

Cause: only the server changed.

Fix: publish the new selector before signing with it, and keep the old one valid during the transition.

### DMARC `p=reject` before alignment is proven

Cause: it is the "secure" setting.

Fix: start at `p=none` with reporting, fix alignment, then move to quarantine and reject.

## Security notes

- Open relays are abused within hours; never relay for unauthenticated users.
- SPF, DKIM and DMARC protect the domain's reputation, not the message contents.
- TLS for SMTP is opportunistic unless enforced with MTA-STS.
- Mailboxes are personal data; retention and access are policy decisions.

## Who uses this

- System administrators: relay and local delivery.
- DevOps engineers: application mail via a provider.
- Network engineers: mail flow and firewalls.
- Security practitioners: spoofing and phishing defence.
- Support staff: "our mail is going to spam".

## Debian and RHEL differences

| Item | Debian family | RHEL family |
|---|---|---|
| MTA | `postfix` | `postfix` |
| Log | `/var/log/mail.log` | `/var/log/maillog` |
| DKIM | `opendkim` | `opendkim` |

## Exercises

**Beginner.** Query the SPF and DMARC records of a domain you own or a public one.

**Intermediate.** Explain the difference between SPF alignment and DKIM alignment.

**Challenge.** Write the DNS records and relay design for a domain that must send application mail but never receive it.

## Knowledge check

1. What does an MTA do that an MDA does not?
2. What does SPF assert?
3. What does DKIM add that SPF cannot?
4. What does DMARC do with a failure?
5. Why is relaying often the right answer?

## Summary and further reading

Mail is DNS policy plus queueing plus reputation. Publish SPF, sign with DKIM, set DMARC deliberately, and relay unless you have a reason to run an MTA.

- `man 1 postfix`, `man 5 postconf`
- RFC 7208 (SPF), RFC 6376 (DKIM), RFC 7489 (DMARC)

## Navigation

Previous: [MariaDB basics](10-mariadb.md)
Next: [Time synchronisation with chrony](12-ntp-and-chrony.md)
Module: [Module 12 overview](README.md)
