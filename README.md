# Byte - Cybersecurity Tools and Scripts

A comprehensive collection of cybersecurity scripts, automation tools, and secure configuration examples designed to help developers learn and implement security best practices.

## 📋 Table of Contents

- [Overview](#overview)
- [Features](#features)
- [Installation](#installation)
- [Quick Start](#quick-start)
- [Scripts](#scripts)
  - [Network Security](#network-security)
  - [Vulnerability Testing](#vulnerability-testing)
  - [Automation](#automation)
- [Secure Configurations](#secure-configurations)
- [Usage Examples](#usage-examples)
- [Best Practices](#best-practices)
- [Legal Disclaimer](#legal-disclaimer)
- [Contributing](#contributing)
- [License](#license)

## 🎯 Overview

This repository contains practical cybersecurity tools and examples to help developers:
- Learn security concepts through hands-on practice
- Automate security tasks and monitoring
- Test for common vulnerabilities
- Implement secure configurations
- Develop better security coding skills

## ✨ Features

### Network Security Tools
- **Port Scanner**: Identify open ports on target systems
- **Subdomain Enumeration**: Discover subdomains for reconnaissance

### Vulnerability Testing
- **SQL Injection Tester**: Detect SQL injection vulnerabilities
- **Password Strength Checker**: Evaluate password security

### Automation Scripts
- **Log Analyzer**: Analyze system logs for security events
- **Backup Automation**: Automated security configuration backups

### Secure Configuration Examples
- **SSH Configuration**: Hardened SSH server settings
- **Nginx Configuration**: Secure web server configuration
- **Firewall Rules**: iptables security rules

## 🚀 Installation

### Prerequisites

- Python 3.7 or higher
- pip (Python package manager)
- Linux/Unix environment (recommended)

### Clone the Repository

```bash
git clone https://github.com/emmanueloppongasamoah007-tech/Byte.git
cd Byte
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

## 🏃 Quick Start

### 1. Network Port Scanning

```bash
# Scan common ports
python3 scripts/network/port_scanner.py -t 192.168.1.1 -s 1 -e 1000

# Scan specific range
python3 scripts/network/port_scanner.py -t example.com -s 80 -e 443
```

### 2. Subdomain Enumeration

```bash
# Create a sample wordlist
python3 scripts/network/subdomain_enum.py --create-wordlist

# Enumerate subdomains
python3 scripts/network/subdomain_enum.py -d example.com -w subdomains.txt
```

### 3. Password Strength Checking

```bash
# Check password strength
python3 scripts/vulnerability/password_checker.py -p "MyP@ssw0rd123"

# Interactive mode
python3 scripts/vulnerability/password_checker.py
```

### 4. Log Analysis

```bash
# Analyze system logs
python3 scripts/automation/log_analyzer.py -f /var/log/auth.log -v
```

## 📚 Scripts

### Network Security

#### Port Scanner (`scripts/network/port_scanner.py`)

Identifies open ports on target systems for security assessment.

**Features:**
- Customizable port range scanning
- Connection timeout configuration
- Detailed scan results with timestamps

**Usage:**
```bash
python3 scripts/network/port_scanner.py -t TARGET -s START_PORT -e END_PORT
```

**Options:**
- `-t, --target`: Target IP address or hostname (required)
- `-s, --start`: Starting port (default: 1)
- `-e, --end`: Ending port (default: 1024)
- `--timeout`: Connection timeout in seconds (default: 1.0)

#### Subdomain Enumerator (`scripts/network/subdomain_enum.py`)

Discovers subdomains of a target domain using DNS enumeration.

**Features:**
- Multi-threaded scanning for speed
- Customizable wordlist support
- Built-in common subdomain wordlist generator

**Usage:**
```bash
python3 scripts/network/subdomain_enum.py -d DOMAIN -w WORDLIST
```

**Options:**
- `-d, --domain`: Target domain
- `-w, --wordlist`: Path to wordlist file
- `-t, --threads`: Number of concurrent threads (default: 10)
- `--create-wordlist`: Create a sample wordlist

### Vulnerability Testing

#### SQL Injection Tester (`scripts/vulnerability/sql_injection_tester.py`)

Detects potential SQL injection vulnerabilities in web applications.

**Features:**
- Tests multiple SQL injection payloads
- Detects common SQL error messages
- Identifies vulnerable parameters

**Usage:**
```bash
python3 scripts/vulnerability/sql_injection_tester.py -u "http://example.com/page?id=1"
```

**⚠️ WARNING:** Only use on systems you own or have permission to test!

#### Password Checker (`scripts/vulnerability/password_checker.py`)

Evaluates password strength and provides improvement recommendations.

**Features:**
- Entropy calculation
- Character type analysis
- Common password detection
- Pattern analysis (sequential, repeated characters)
- Detailed security recommendations

**Usage:**
```bash
python3 scripts/vulnerability/password_checker.py -p "YourPassword123!"
```

### Automation

#### Log Analyzer (`scripts/automation/log_analyzer.py`)

Analyzes system logs for security events and suspicious activities.

**Features:**
- Detects failed login attempts
- Identifies privilege escalation events
- Finds potential port scans and DDoS activity
- Tracks suspicious IP addresses
- Provides security recommendations

**Usage:**
```bash
python3 scripts/automation/log_analyzer.py -f /var/log/auth.log -v
```

#### Backup Automation (`scripts/automation/backup_automation.py`)

Automates backup of critical security configurations and logs.

**Features:**
- Compressed archive creation
- SHA256 checksum generation
- Backup verification
- Automatic cleanup of old backups

**Usage:**
```bash
# Create backup
python3 scripts/automation/backup_automation.py -s /etc/ssh -b /backups

# Verify backup
python3 scripts/automation/backup_automation.py --verify /backups/backup_file.tar.gz
```

## 🔒 Secure Configurations

### SSH Configuration (`configs/secure-examples/ssh_config_secure.conf`)

Hardened SSH server configuration with:
- Disabled root login
- Key-based authentication only
- Strong cryptographic algorithms
- Rate limiting
- Comprehensive logging

### Nginx Configuration (`configs/secure-examples/nginx_config_secure.conf`)

Secure web server configuration featuring:
- TLS 1.2/1.3 only
- Strong cipher suites
- Security headers (HSTS, CSP, X-Frame-Options)
- Rate limiting
- Request size limits

### Firewall Rules (`configs/secure-examples/firewall_rules.sh`)

iptables firewall script with:
- Default deny policy
- Protection against common attacks
- Rate limiting
- Connection tracking
- Detailed logging

## 💡 Usage Examples

### Example 1: Security Audit of a System

```bash
# 1. Scan for open ports
python3 scripts/network/port_scanner.py -t 192.168.1.100 -s 1 -e 65535

# 2. Analyze authentication logs
python3 scripts/automation/log_analyzer.py -f /var/log/auth.log -v

# 3. Create security backup
python3 scripts/automation/backup_automation.py -s /etc/ssh /etc/nginx -b /backups
```

### Example 2: Web Application Security Testing

```bash
# 1. Enumerate subdomains
python3 scripts/network/subdomain_enum.py -d example.com -w subdomains.txt

# 2. Test for SQL injection
python3 scripts/vulnerability/sql_injection_tester.py -u "http://example.com/search?q=test"

# 3. Check password policy
python3 scripts/vulnerability/password_checker.py -p "UserPassword123"
```

## 🛡️ Best Practices

1. **Permission**: Always obtain proper authorization before testing any system
2. **Testing Environment**: Practice in controlled lab environments first
3. **Regular Updates**: Keep security tools and configurations updated
4. **Logging**: Enable comprehensive logging for all security activities
5. **Least Privilege**: Apply the principle of least privilege in configurations
6. **Defense in Depth**: Use multiple layers of security controls
7. **Monitoring**: Regularly monitor logs and security events
8. **Backups**: Maintain regular backups of critical configurations

## ⚖️ Legal Disclaimer

**IMPORTANT:** These tools are provided for educational and authorized security testing purposes only. 

- Only use these tools on systems you own or have explicit written permission to test
- Unauthorized access to computer systems is illegal in most jurisdictions
- The authors assume no liability for misuse of these tools
- Users are responsible for complying with all applicable laws and regulations

## 🤝 Contributing

Contributions are welcome! Please:

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests if applicable
5. Submit a pull request

## 📄 License

This project is licensed under the terms specified in the LICENSE file.

## 📞 Support

For questions, issues, or suggestions:
- Open an issue on GitHub
- Review existing documentation
- Check the examples provided

## 🔗 Resources

### Learning Resources
- [OWASP Top 10](https://owasp.org/www-project-top-ten/)
- [NIST Cybersecurity Framework](https://www.nist.gov/cyberframework)
- [CIS Benchmarks](https://www.cisecurity.org/cis-benchmarks/)

### Related Tools
- [Nmap](https://nmap.org/) - Network scanner
- [Metasploit](https://www.metasploit.com/) - Penetration testing framework
- [Burp Suite](https://portswigger.net/burp) - Web security testing
- [Wireshark](https://www.wireshark.org/) - Network protocol analyzer

---

**Remember**: With great power comes great responsibility. Use these tools ethically and legally!
