# Module 12 exercises

Three tiers. Attempt each before reading `solutions.md`.

## Beginner

1. List the six steps of the service lifecycle.
2. Show which configuration files nginx actually loads.
3. Prove a security header is sent on a 200 and a 404.
4. Print the subject, issuer and protocol of a site's certificate.
5. Create a PostgreSQL role and database.

## Intermediate

6. Enable an Apache site and fix a 403 caused by the document root.
7. Reproduce a 502 through nginx and quote the log line.
8. Write a zone, validate it, and prove AXFR is refused.
9. Validate a DHCP configuration without restarting the server.
10. Read the grants of a MariaDB user and prove the boundary.

## Challenge

11. Put an application behind a proxy with two backends and health-based retry, then kill one and show the client never sees a failure.
12. Design TLS for a host serving three names, with automatic renewal and a reload hook.
13. Decide relay-only versus self-hosted mail for a domain that sends notifications, and justify it with DNS records.
14. Write the incident record for a service outage, using the six-step loop as the evidence structure.
