#!/bin/bash

# Set password for the user via environment variable. This allows each
# unix container to have their own password passed in by clab, helping 
# to avoid one user from accidentally signing into another's container.
echo "clab:$LONI_LAB_PASSWORD" | chpasswd

# Enable highlighting in vim
echo "syntax on" > /home/clab/.vimrc

# Add poetry to PATH so it's a little easier
export PATH="$HOME/.local/bin:$PATH"

# Required in some environments, like ours, to make clab happy
/sbin/sysctl -w net.ipv6.conf.all.disable_ipv6=1 2>/dev/null
/sbin/sysctl -w net.ipv6.conf.default.disable_ipv6=1 2>/dev/null
/sbin/sysctl -w net.ipv6.conf.lo.disable_ipv6=1 2>/dev/null

/usr/sbin/sshd -D
