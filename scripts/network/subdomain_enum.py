#!/usr/bin/env python3
"""
Subdomain Enumeration Tool
Discover subdomains of a target domain for reconnaissance purposes.
"""

import socket
import argparse
import sys
from concurrent.futures import ThreadPoolExecutor, as_completed

def check_subdomain(subdomain, domain, timeout=2):
    """
    Check if a subdomain exists by attempting DNS resolution.
    
    Args:
        subdomain: Subdomain to check
        domain: Base domain
        timeout: DNS lookup timeout
    
    Returns:
        tuple: (full_domain, ip_address) if found, None otherwise
    """
    full_domain = f"{subdomain}.{domain}"
    try:
        socket.setdefaulttimeout(timeout)
        ip = socket.gethostbyname(full_domain)
        return (full_domain, ip)
    except socket.gaierror:
        return None
    except Exception:
        return None

def enumerate_subdomains(domain, wordlist_file, threads=10, timeout=2):
    """
    Enumerate subdomains using a wordlist.
    
    Args:
        domain: Target domain
        wordlist_file: Path to wordlist file
        threads: Number of concurrent threads
        timeout: DNS lookup timeout
    """
    print(f"\n{'=' * 60}")
    print(f"Subdomain Enumeration for: {domain}")
    print(f"{'=' * 60}\n")
    
    try:
        with open(wordlist_file, 'r') as f:
            subdomains = [line.strip() for line in f if line.strip()]
    except FileNotFoundError:
        print(f"Error: Wordlist file '{wordlist_file}' not found")
        sys.exit(1)
    
    found_subdomains = []
    
    with ThreadPoolExecutor(max_workers=threads) as executor:
        futures = {executor.submit(check_subdomain, sub, domain, timeout): sub 
                  for sub in subdomains}
        
        for future in as_completed(futures):
            result = future.result()
            if result:
                full_domain, ip = result
                print(f"[+] Found: {full_domain} -> {ip}")
                found_subdomains.append(result)
    
    print(f"\n{'=' * 60}")
    print(f"Enumeration Complete: {len(found_subdomains)} subdomain(s) found")
    print(f"{'=' * 60}\n")
    
    return found_subdomains

def create_sample_wordlist(filename="subdomains.txt"):
    """Create a sample subdomain wordlist."""
    common_subdomains = [
        "www", "mail", "ftp", "localhost", "webmail", "smtp", "pop", "ns1",
        "webdisk", "ns2", "cpanel", "whm", "autodiscover", "autoconfig",
        "m", "imap", "test", "ns", "blog", "pop3", "dev", "www2", "admin",
        "forum", "news", "vpn", "ns3", "mail2", "new", "mysql", "old",
        "lists", "support", "mobile", "mx", "static", "docs", "beta", "shop"
    ]
    
    with open(filename, 'w') as f:
        for subdomain in common_subdomains:
            f.write(f"{subdomain}\n")
    
    print(f"Sample wordlist created: {filename}")

def main():
    parser = argparse.ArgumentParser(
        description="Subdomain Enumeration Tool",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python3 subdomain_enum.py -d example.com -w subdomains.txt
  python3 subdomain_enum.py -d example.com -w subdomains.txt -t 20
  python3 subdomain_enum.py --create-wordlist
        """
    )
    
    parser.add_argument('-d', '--domain', help='Target domain')
    parser.add_argument('-w', '--wordlist', help='Wordlist file')
    parser.add_argument('-t', '--threads', type=int, default=10,
                       help='Number of threads (default: 10)')
    parser.add_argument('--timeout', type=float, default=2.0,
                       help='DNS timeout in seconds (default: 2.0)')
    parser.add_argument('--create-wordlist', action='store_true',
                       help='Create a sample wordlist file')
    
    args = parser.parse_args()
    
    if args.create_wordlist:
        create_sample_wordlist()
        sys.exit(0)
    
    if not args.domain or not args.wordlist:
        parser.print_help()
        sys.exit(1)
    
    enumerate_subdomains(args.domain, args.wordlist, args.threads, args.timeout)

if __name__ == "__main__":
    main()
