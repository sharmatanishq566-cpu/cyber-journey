\# TryHackMe — Linux Fundamentals

\*\*Room:\*\* Linux Fundamentals  

\*\*Date:\*\* 2025-09-16  

\*\*Summary:\*\*  

Short: This room helped me learn basic Linux commands, file permissions, navigation, and simple shell operations needed for cybersecurity labs.



---



\## Steps / Notes



\### Task 1 — Getting started \& navigation

\- Commands used:

&nbsp; - `pwd` — show current directory

&nbsp; - `ls -la` — list files with details

&nbsp; - `cd /path/to/dir` — change directory

\- Notes:

&nbsp; - Remember `~` is home. Use `cd ~` to return.



\### Task 2 — Reading files \& basic file ops

\- Commands used:

&nbsp; - `cat filename`

&nbsp; - `less filename`

&nbsp; - `cp src dest`, `mv src dest`, `rm filename`

\- Notes:

&nbsp; - Use `chmod` to change permissions (e.g., `chmod +x file.sh`)



\### Task 3 — Users \& permissions

\- Commands used:

&nbsp; - `whoami`, `id`, `ls -l`

&nbsp; - `sudo` for elevated commands

\- Notes:

&nbsp; - Password prompt hides input — type carefully.



---



\## Commands used (copyable)

```bash

pwd

ls -la

cd ~

cat /etc/passwd

whoami

sudo -l

```



---



\## Lessons learnt / Remediation

\- Practice these commands daily until they feel natural.

\- Use `man <command>` to read manual pages (e.g., `man ls`).

\- Keep a short cheatsheet of 10 commands you use most.



---



\## References

\- TryHackMe — Linux Fundamentals room (https://tryhackme.com/room/linuxfundamentals)

\- OverTheWire — Bandit (https://overthewire.org/wargames/bandit/)



