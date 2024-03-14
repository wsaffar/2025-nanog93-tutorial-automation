#!/bin/bash

# Set password for the user via environment variable. This allows each
# unix container to have their own password passed in by clab, helping 
# to avoid one user from accidentally signing into another's container.
echo "clab:$LONI_LAB_PASSWORD" | chpasswd

# Give users root of their own unix containers because we're nice
echo "clab ALL=(ALL) NOPASSWD: ALL" > /etc/sudoers.d/clab
chmod 0440 /etc/sudoers.d/clab

# Enable highlighting in vim
echo "syntax on" > /home/clab/.vimrc

# Required in some environments, like ours, to make clab happy
/sbin/sysctl -w net.ipv6.conf.all.disable_ipv6=1 2>/dev/null
/sbin/sysctl -w net.ipv6.conf.default.disable_ipv6=1 2>/dev/null
/sbin/sysctl -w net.ipv6.conf.lo.disable_ipv6=1 2>/dev/null

/usr/sbin/sshd -D
