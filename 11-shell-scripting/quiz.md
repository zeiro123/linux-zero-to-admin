# Module 11 quiz

Twenty questions. Answers and explanations in `solutions.md`, in the same order.

## Section 1: execution and expansion

1. What does the kernel do with a shebang line?
2. What decides whether `./script` can run at all?
3. What produces `bad interpreter`?
4. How do single and double quotes differ?
5. Which command puts a variable into a child process's environment?
6. Which expansion supplies a default for an unset variable?
7. What is the difference between `"$@"` and `"$*"`?
8. What does exit code 127 mean?

## Section 2: control flow

9. What can `[[ ]]` do that `[ ]` cannot?
10. What does `case` require at the end of each branch?
11. What do `IFS=` and `read -r` each prevent?
12. Which byte can never appear in a filename, and which tool exploits that?
13. Which keyword keeps a variable inside a function?
14. How does a function return a value, and how does it return a status?
15. What does `"${a[@]}"` expand to?

## Section 3: robustness

16. Which declaration creates an associative array?
17. What do `read -s` and `read -t` do?
18. In which cases does `set -e` not exit?
19. What does `set -o pipefail` change?
20. Why is `mktemp` safer than a fixed temporary filename?
