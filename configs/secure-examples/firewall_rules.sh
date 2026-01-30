# Secure Firewall Rules (iptables)
# 
# This script sets up a secure firewall using iptables
# Customize these rules based on your specific requirements

#!/bin/bash

# ============================================================================
# Initial Setup
# ============================================================================

# Flush existing rules
iptables -F
iptables -X
iptables -t nat -F
iptables -t nat -X
iptables -t mangle -F
iptables -t mangle -X

# Set default policies (DROP all by default)
iptables -P INPUT DROP
iptables -P FORWARD DROP
iptables -P OUTPUT ACCEPT

# ============================================================================
# Allow Loopback Traffic
# ============================================================================

iptables -A INPUT -i lo -j ACCEPT
iptables -A OUTPUT -o lo -j ACCEPT

# ============================================================================
# Allow Established and Related Connections
# ============================================================================

iptables -A INPUT -m conntrack --ctstate ESTABLISHED,RELATED -j ACCEPT

# ============================================================================
# Drop Invalid Packets
# ============================================================================

iptables -A INPUT -m conntrack --ctstate INVALID -j DROP

# ============================================================================
# Protection Against Common Attacks
# ============================================================================

# Protection against SYN flood attacks
iptables -A INPUT -p tcp --syn -m limit --limit 1/s --limit-burst 3 -j ACCEPT

# Protection against port scanning
iptables -A INPUT -p tcp --tcp-flags ALL NONE -j DROP
iptables -A INPUT -p tcp --tcp-flags ALL ALL -j DROP
iptables -A INPUT -p tcp --tcp-flags SYN,FIN SYN,FIN -j DROP
iptables -A INPUT -p tcp --tcp-flags SYN,RST SYN,RST -j DROP

# Drop fragmented packets
iptables -A INPUT -f -j DROP

# Drop XMAS packets
iptables -A INPUT -p tcp --tcp-flags ALL FIN,PSH,URG -j DROP

# Drop NULL packets
iptables -A INPUT -p tcp --tcp-flags ALL NONE -j DROP

# ============================================================================
# ICMP (Ping) - Rate Limited
# ============================================================================

# Allow ping but rate limit it
iptables -A INPUT -p icmp --icmp-type echo-request -m limit --limit 1/s -j ACCEPT
iptables -A INPUT -p icmp --icmp-type echo-request -j DROP

# ============================================================================
# SSH Access
# ============================================================================

# Allow SSH from specific IP or subnet (change to your management IP)
iptables -A INPUT -p tcp -s 192.168.1.0/24 --dport 22 -m conntrack --ctstate NEW,ESTABLISHED -j ACCEPT

# Or allow SSH from anywhere with rate limiting (less secure)
# iptables -A INPUT -p tcp --dport 22 -m conntrack --ctstate NEW -m recent --set
# iptables -A INPUT -p tcp --dport 22 -m conntrack --ctstate NEW -m recent --update --seconds 60 --hitcount 4 -j DROP
# iptables -A INPUT -p tcp --dport 22 -m conntrack --ctstate NEW,ESTABLISHED -j ACCEPT

# ============================================================================
# HTTP and HTTPS
# ============================================================================

# Allow HTTP
iptables -A INPUT -p tcp --dport 80 -m conntrack --ctstate NEW,ESTABLISHED -j ACCEPT

# Allow HTTPS
iptables -A INPUT -p tcp --dport 443 -m conntrack --ctstate NEW,ESTABLISHED -j ACCEPT

# ============================================================================
# DNS (if running DNS server)
# ============================================================================

# iptables -A INPUT -p udp --dport 53 -j ACCEPT
# iptables -A INPUT -p tcp --dport 53 -j ACCEPT

# ============================================================================
# Mail Server (if running mail server)
# ============================================================================

# SMTP
# iptables -A INPUT -p tcp --dport 25 -j ACCEPT

# POP3S
# iptables -A INPUT -p tcp --dport 995 -j ACCEPT

# IMAPS
# iptables -A INPUT -p tcp --dport 993 -j ACCEPT

# ============================================================================
# MySQL/PostgreSQL (if needed, restrict to specific IPs)
# ============================================================================

# MySQL
# iptables -A INPUT -p tcp -s 192.168.1.0/24 --dport 3306 -j ACCEPT

# PostgreSQL
# iptables -A INPUT -p tcp -s 192.168.1.0/24 --dport 5432 -j ACCEPT

# ============================================================================
# Rate Limiting for HTTP/HTTPS (DDoS Protection)
# ============================================================================

# Limit new connections per IP
iptables -A INPUT -p tcp --dport 80 -m conntrack --ctstate NEW -m recent --set
iptables -A INPUT -p tcp --dport 80 -m conntrack --ctstate NEW -m recent --update --seconds 10 --hitcount 20 -j DROP

iptables -A INPUT -p tcp --dport 443 -m conntrack --ctstate NEW -m recent --set
iptables -A INPUT -p tcp --dport 443 -m conntrack --ctstate NEW -m recent --update --seconds 10 --hitcount 20 -j DROP

# ============================================================================
# Logging (Optional but Recommended)
# ============================================================================

# Log dropped packets (rate limited to avoid log flooding)
iptables -A INPUT -m limit --limit 5/min -j LOG --log-prefix "iptables_INPUT_denied: " --log-level 7

# ============================================================================
# Default Action for Unmatched Traffic
# ============================================================================

# Drop everything else
iptables -A INPUT -j DROP

# ============================================================================
# Save Rules
# ============================================================================

# Save iptables rules (Debian/Ubuntu)
# iptables-save > /etc/iptables/rules.v4

# Save iptables rules (RedHat/CentOS)
# service iptables save

# ============================================================================
# IPv6 Rules (if using IPv6)
# ============================================================================

# Similar rules should be applied for IPv6 using ip6tables

# ============================================================================
# NOTES:
# ============================================================================
#
# 1. Make this script executable:
#    chmod +x firewall_rules.sh
#
# 2. Run the script:
#    sudo ./firewall_rules.sh
#
# 3. Make rules persistent:
#    Ubuntu/Debian: sudo apt-get install iptables-persistent
#    RedHat/CentOS: sudo systemctl enable iptables
#
# 4. View current rules:
#    sudo iptables -L -v -n
#
# 5. Test before deploying to production!
#
# 6. Keep a backup connection open when testing!
#
# 7. Consider using UFW (Uncomplicated Firewall) for easier management:
#    sudo ufw enable
#    sudo ufw allow 22/tcp
#    sudo ufw allow 80/tcp
#    sudo ufw allow 443/tcp
#
# ============================================================================
