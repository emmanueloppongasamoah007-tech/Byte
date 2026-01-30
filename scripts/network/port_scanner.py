#!/usr/bin/env python3
"""
Network Port Scanner
A simple yet effective port scanner for identifying open ports on target systems.
"""

import socket
import argparse
from datetime import datetime
import sys

def scan_port(target, port, timeout=1):
    """
    Scan a single port on the target host.
    
    Args:
        target: IP address or hostname to scan
        port: Port number to check
        timeout: Connection timeout in seconds
    
    Returns:
        bool: True if port is open, False otherwise
    """
    try:
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.settimeout(timeout)
        result = sock.connect_ex((target, port))
        sock.close()
        return result == 0
    except socket.gaierror:
        print(f"Error: Hostname {target} could not be resolved")
        sys.exit(1)
    except socket.error:
        print(f"Error: Could not connect to {target}")
        sys.exit(1)

def scan_ports(target, start_port, end_port, timeout=1):
    """
    Scan a range of ports on the target host.
    
    Args:
        target: IP address or hostname to scan
        start_port: Starting port number
        end_port: Ending port number
        timeout: Connection timeout in seconds
    """
    print(f"\n{'=' * 50}")
    print(f"Scanning Target: {target}")
    print(f"Port Range: {start_port}-{end_port}")
    print(f"Time Started: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print(f"{'=' * 50}\n")
    
    open_ports = []
    
    try:
        for port in range(start_port, end_port + 1):
            if scan_port(target, port, timeout):
                print(f"Port {port}: OPEN")
                open_ports.append(port)
    except KeyboardInterrupt:
        print("\n\nScan interrupted by user")
        sys.exit(0)
    
    print(f"\n{'=' * 50}")
    print(f"Scan Complete: {len(open_ports)} open port(s) found")
    print(f"Time Finished: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print(f"{'=' * 50}\n")

def main():
    parser = argparse.ArgumentParser(
        description="Network Port Scanner - Identify open ports on target systems",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python3 port_scanner.py -t 192.168.1.1 -s 1 -e 1000
  python3 port_scanner.py -t example.com -s 80 -e 443
        """
    )
    
    parser.add_argument('-t', '--target', required=True, 
                       help='Target IP address or hostname')
    parser.add_argument('-s', '--start', type=int, default=1,
                       help='Starting port (default: 1)')
    parser.add_argument('-e', '--end', type=int, default=1024,
                       help='Ending port (default: 1024)')
    parser.add_argument('--timeout', type=float, default=1.0,
                       help='Connection timeout in seconds (default: 1.0)')
    
    args = parser.parse_args()
    
    if args.start < 1 or args.start > 65535:
        print("Error: Start port must be between 1 and 65535")
        sys.exit(1)
    
    if args.end < 1 or args.end > 65535:
        print("Error: End port must be between 1 and 65535")
        sys.exit(1)
    
    if args.start > args.end:
        print("Error: Start port must be less than or equal to end port")
        sys.exit(1)
    
    scan_ports(args.target, args.start, args.end, args.timeout)

if __name__ == "__main__":
    main()
