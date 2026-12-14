# Module 12 quiz

Twenty questions. Answers and explanations in `solutions.md`, in the same order.

## Section 1: web and TLS

1. What is the difference between `is-active` and `is-enabled`?
2. What does `nginx -T` show that `nginx -t` does not?
3. How is an nginx site enabled?
4. Why use `add_header ... always`?
5. What do `a2ensite` and `a2enmod` each do?
6. Why does a non-default Apache document root return 403?
7. What does 403 usually mean on a fresh Apache install?
8. What does `openssl s_client` do?
9. What must a server send besides its leaf certificate?
10. Why does a renewed certificate not take effect immediately?

## Section 2: proxying and DNS

11. What does 502 mean from a reverse proxy?
12. Which header preserves the client address?
13. Which header tells an application that TLS terminated upstream?
14. Which tool validates a BIND zone file?
15. What does the SOA serial control?
16. What stops zone transfers?
17. What tests a DHCP configuration?
18. What does `authoritative` change in `dhcpd`?

## Section 3: data and time

19. What does `peer` authentication require in PostgreSQL?
20. What does `bind-address = 127.0.0.1` mean for MariaDB?
