#!/usr/bin/env python3
"""
Log Analyzer for Security Events
Analyze system logs for suspicious activities and security events.
"""

import re
import argparse
import sys
from datetime import datetime
from collections import Counter

# Patterns for different types of security events
PATTERNS = {
    'failed_login': [
        r'Failed password for',
        r'authentication failure',
        r'Invalid user',
        r'Failed login',
    ],
    'successful_login': [
        r'Accepted password for',
        r'session opened for user',
        r'Successful login',
    ],
    'privilege_escalation': [
        r'sudo:.*COMMAND',
        r'su:.*session opened',
        r'elevated privileges',
    ],
    'port_scan': [
        r'SYN.*flags:.*S',
        r'port scan detected',
        r'Possible port scan',
    ],
    'ddos_attack': [
        r'SYN flood',
        r'DDoS attack',
        r'rate limit exceeded',
    ],
}

def analyze_log_file(log_file, verbose=False):
    """
    Analyze a log file for security events.
    
    Args:
        log_file: Path to log file
        verbose: Print detailed matches
    
    Returns:
        dict: Analysis results
    """
    results = {
        'failed_login': [],
        'successful_login': [],
        'privilege_escalation': [],
        'port_scan': [],
        'ddos_attack': [],
        'suspicious_ips': Counter(),
    }
    
    try:
        with open(log_file, 'r', encoding='utf-8', errors='ignore') as f:
            for line_num, line in enumerate(f, 1):
                # Check each pattern category
                for category, patterns in PATTERNS.items():
                    for pattern in patterns:
                        if re.search(pattern, line, re.IGNORECASE):
                            results[category].append({
                                'line_num': line_num,
                                'content': line.strip()
                            })
                            
                            # Extract IP addresses
                            ips = re.findall(r'\b(?:\d{1,3}\.){3}\d{1,3}\b', line)
                            for ip in ips:
                                if not ip.startswith('127.') and not ip.startswith('0.'):
                                    results['suspicious_ips'][ip] += 1
                            break
    
    except FileNotFoundError:
        print(f"Error: Log file '{log_file}' not found")
        sys.exit(1)
    except PermissionError:
        print(f"Error: Permission denied reading '{log_file}'")
        sys.exit(1)
    
    return results

def print_analysis(results, verbose=False):
    """Print analysis results."""
    print(f"\n{'=' * 60}")
    print(f"Security Log Analysis Results")
    print(f"{'=' * 60}\n")
    
    # Summary
    print("Event Summary:")
    print(f"  Failed Login Attempts: {len(results['failed_login'])}")
    print(f"  Successful Logins: {len(results['successful_login'])}")
    print(f"  Privilege Escalations: {len(results['privilege_escalation'])}")
    print(f"  Potential Port Scans: {len(results['port_scan'])}")
    print(f"  Potential DDoS Activity: {len(results['ddos_attack'])}")
    
    # Suspicious IPs
    if results['suspicious_ips']:
        print(f"\nTop 10 Suspicious IP Addresses:")
        for ip, count in results['suspicious_ips'].most_common(10):
            print(f"  {ip}: {count} events")
    
    # Detailed output if verbose
    if verbose:
        for category in ['failed_login', 'privilege_escalation', 'port_scan', 'ddos_attack']:
            if results[category]:
                print(f"\n{category.replace('_', ' ').title()} Details:")
                for event in results[category][:10]:  # Show first 10
                    print(f"  Line {event['line_num']}: {event['content'][:80]}...")
                if len(results[category]) > 10:
                    print(f"  ... and {len(results[category]) - 10} more")
    
    # Security recommendations
    print(f"\n{'=' * 60}")
    print("Security Recommendations:")
    
    if len(results['failed_login']) > 10:
        print("  ⚠ High number of failed login attempts detected")
        print("    - Consider implementing fail2ban or similar")
        print("    - Review authentication logs")
    
    if len(results['privilege_escalation']) > 0:
        print("  ⚠ Privilege escalation events detected")
        print("    - Review sudo/su activities")
        print("    - Verify authorized administrative actions")
    
    if len(results['port_scan']) > 0:
        print("  ⚠ Potential port scanning detected")
        print("    - Review firewall rules")
        print("    - Consider implementing IDS/IPS")
    
    if len(results['ddos_attack']) > 0:
        print("  ⚠ Potential DDoS activity detected")
        print("    - Enable rate limiting")
        print("    - Consider DDoS protection service")
    
    if results['suspicious_ips'].most_common(1):
        top_ip = results['suspicious_ips'].most_common(1)[0]
        if top_ip[1] > 50:
            print(f"  ⚠ High activity from {top_ip[0]} ({top_ip[1]} events)")
            print("    - Consider blocking this IP")
    
    print(f"{'=' * 60}\n")

def main():
    parser = argparse.ArgumentParser(
        description="Security Log Analyzer",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python3 log_analyzer.py -f /var/log/auth.log
  python3 log_analyzer.py -f /var/log/syslog -v
  python3 log_analyzer.py -f access.log --verbose
  
Common log files to analyze:
  - /var/log/auth.log (authentication events)
  - /var/log/syslog (system logs)
  - /var/log/secure (RedHat/CentOS)
  - /var/log/apache2/access.log (web server)
        """
    )
    
    parser.add_argument('-f', '--file', required=True,
                       help='Log file to analyze')
    parser.add_argument('-v', '--verbose', action='store_true',
                       help='Show detailed event information')
    
    args = parser.parse_args()
    
    results = analyze_log_file(args.file, args.verbose)
    print_analysis(results, args.verbose)

if __name__ == "__main__":
    main()
