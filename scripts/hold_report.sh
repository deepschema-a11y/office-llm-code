# hold_report.sh - show held packages and the running kernel (Debian, Ubuntu)
uname -r
apt-mark showhold
apt list --upgradable 2>/dev/null | grep -Ei "nvidia|linux-image" || echo "no driver or kernel updates pending"
