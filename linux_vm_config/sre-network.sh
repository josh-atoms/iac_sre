#!/bin/bash
# Flush existing NAT rules to prevent duplicates
iptables -t nat -F
iptables -F FORWARD

# Enable host forwarding
sysctl -w net.ipv4.ip_forward=1

# Masquerade traffic for both Data Centers
iptables -t nat -A POSTROUTING -s 192.168.122.0/24 -o wlp0s20f3 -j MASQUERADE
iptables -t nat -A POSTROUTING -s 192.168.123.0/24 -o wlp0s20f3 -j MASQUERADE

# Allow forwarding between the virtual bridges and the host
iptables -A FORWARD -m state --state RELATED,ESTABLISHED -j ACCEPT
iptables -A FORWARD -i virbr0 -j ACCEPT
iptables -A FORWARD -i virbr1 -j ACCEPT