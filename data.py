# Sample SSH logs
ssh_logs = [
    "Dec 01 14:20:01 server01 sshd[1024]: Accepted password for admin from 192.168.1.10 port 51234 ssh2",
    "Dec 01 14:21:05 server01 sshd[1025]: Failed password for root from 203.0.113.45 port 48321 ssh2",
    "Dec 01 14:21:09 server01 sshd[1026]: Failed password for root from 203.0.113.45 port 48322 ssh2",
    "Dec 01 14:21:14 server01 sshd[1027]: Failed password for root from 203.0.113.45 port 48323 ssh2",
    "Dec 01 14:25:02 server01 sshd[1028]: Accepted password for student from 192.168.1.15 port 52109 ssh2",
    "Dec 01 14:30:11 server01 sshd[1029]: Failed password for admin from 198.51.100.82 port 39124 ssh2",
    "Dec 01 14:30:16 server01 sshd[1030]: Failed password for admin from 198.51.100.82 port 39125 ssh2",
    "Dec 01 14:35:22 server01 sshd[1031]: Failed password for guest from 203.0.113.99 port 61234 ssh2",
    "Dec 01 14:40:03 server01 sshd[1032]: Accepted password for user from 192.168.1.20 port 50123 ssh2",
    "Dec 01 14:45:17 server01 sshd[1033]: Failed password for ubuntu from 198.51.100.67 port 42319 ssh2"
]

# Known suspicious or banned IP addresses
banned_ips = [
    "203.0.113.99",
    "198.51.100.67"
]

# Previously analyzed logs
history = []