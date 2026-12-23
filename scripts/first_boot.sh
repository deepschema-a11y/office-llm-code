# first_boot.sh - read-only report of basic settings on a Linux server
hostnamectl
timedatectl | grep -E "Time zone|synchronized"
getent group sudo
grep -rhE "^\s*PasswordAuthentication" /etc/ssh/sshd_config /etc/ssh/sshd_config.d 2>/dev/null
df -h / | tail -1
