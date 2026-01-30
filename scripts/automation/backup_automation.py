#!/usr/bin/env python3
"""
Security Backup Automation Script
Automated backup of critical security configurations and logs.
"""

import os
import sys
import argparse
import shutil
import tarfile
import hashlib
from datetime import datetime
from pathlib import Path

def calculate_checksum(filepath):
    """
    Calculate SHA256 checksum of a file.
    
    Args:
        filepath: Path to file
    
    Returns:
        str: Hex digest of checksum
    """
    sha256 = hashlib.sha256()
    with open(filepath, 'rb') as f:
        for chunk in iter(lambda: f.read(4096), b''):
            sha256.update(chunk)
    return sha256.hexdigest()

def create_backup(source_paths, backup_dir, compression='gz'):
    """
    Create a backup archive of specified paths.
    
    Args:
        source_paths: List of paths to backup
        backup_dir: Directory to store backup
        compression: Compression type (gz, bz2, xz)
    
    Returns:
        str: Path to created backup file
    """
    # Create backup directory if it doesn't exist
    Path(backup_dir).mkdir(parents=True, exist_ok=True)
    
    # Generate backup filename with timestamp
    timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
    backup_file = os.path.join(backup_dir, f'security_backup_{timestamp}.tar.{compression}')
    
    print(f"\nCreating backup: {backup_file}")
    print(f"{'=' * 60}")
    
    # Create tar archive
    mode = f'w:{compression}'
    with tarfile.open(backup_file, mode) as tar:
        for source in source_paths:
            if os.path.exists(source):
                print(f"Adding: {source}")
                tar.add(source, arcname=os.path.basename(source))
            else:
                print(f"Warning: {source} not found, skipping...")
    
    # Calculate checksum
    checksum = calculate_checksum(backup_file)
    
    # Save checksum file
    checksum_file = f"{backup_file}.sha256"
    with open(checksum_file, 'w') as f:
        f.write(f"{checksum}  {os.path.basename(backup_file)}\n")
    
    print(f"\n{'=' * 60}")
    print(f"Backup created successfully!")
    print(f"Location: {backup_file}")
    print(f"Size: {os.path.getsize(backup_file) / (1024*1024):.2f} MB")
    print(f"Checksum: {checksum}")
    print(f"Checksum saved to: {checksum_file}")
    print(f"{'=' * 60}\n")
    
    return backup_file

def cleanup_old_backups(backup_dir, keep_count=5):
    """
    Remove old backups, keeping only the most recent ones.
    
    Args:
        backup_dir: Directory containing backups
        keep_count: Number of backups to keep
    """
    if not os.path.exists(backup_dir):
        return
    
    # Get all backup files (support all compression formats)
    backup_files = []
    for file in os.listdir(backup_dir):
        if file.startswith('security_backup_') and (
            file.endswith('.tar.gz') or 
            file.endswith('.tar.bz2') or 
            file.endswith('.tar.xz')
        ):
            filepath = os.path.join(backup_dir, file)
            backup_files.append((filepath, os.path.getmtime(filepath)))
    
    # Sort by modification time (newest first)
    backup_files.sort(key=lambda x: x[1], reverse=True)
    
    # Remove old backups
    if len(backup_files) > keep_count:
        print(f"\nCleaning up old backups (keeping {keep_count} most recent)...")
        for filepath, _ in backup_files[keep_count:]:
            print(f"Removing: {filepath}")
            os.remove(filepath)
            # Remove checksum file if exists
            checksum_file = f"{filepath}.sha256"
            if os.path.exists(checksum_file):
                os.remove(checksum_file)

def verify_backup(backup_file):
    """
    Verify backup integrity using checksum.
    
    Args:
        backup_file: Path to backup file
    
    Returns:
        bool: True if verification successful
    """
    checksum_file = f"{backup_file}.sha256"
    
    if not os.path.exists(checksum_file):
        print("Error: Checksum file not found")
        return False
    
    # Read expected checksum
    with open(checksum_file, 'r') as f:
        expected_checksum = f.read().split()[0]
    
    # Calculate actual checksum
    print(f"\nVerifying backup integrity...")
    actual_checksum = calculate_checksum(backup_file)
    
    if actual_checksum == expected_checksum:
        print("✓ Backup verification successful!")
        return True
    else:
        print("✗ Backup verification failed!")
        print(f"Expected: {expected_checksum}")
        print(f"Actual: {actual_checksum}")
        return False

def main():
    parser = argparse.ArgumentParser(
        description="Security Backup Automation Script",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  # Backup specific files
  python3 backup_automation.py -s /etc/ssh/sshd_config -b /backups
  
  # Backup multiple paths
  python3 backup_automation.py -s /etc/ssh /etc/firewall -b /backups
  
  # Backup with cleanup (keep 3 most recent)
  python3 backup_automation.py -s /etc/ssh -b /backups --cleanup 3
  
  # Verify a backup
  python3 backup_automation.py --verify /backups/security_backup_20260130_120000.tar.gz
        """
    )
    
    parser.add_argument('-s', '--source', nargs='+',
                       help='Source paths to backup')
    parser.add_argument('-b', '--backup-dir', default='./backups',
                       help='Backup directory (default: ./backups)')
    parser.add_argument('-c', '--compression', choices=['gz', 'bz2', 'xz'],
                       default='gz', help='Compression type (default: gz)')
    parser.add_argument('--cleanup', type=int,
                       help='Keep only N most recent backups')
    parser.add_argument('--verify', help='Verify a backup file')
    
    args = parser.parse_args()
    
    # Verify mode
    if args.verify:
        if verify_backup(args.verify):
            sys.exit(0)
        else:
            sys.exit(1)
    
    # Backup mode
    if not args.source:
        parser.print_help()
        sys.exit(1)
    
    backup_file = create_backup(args.source, args.backup_dir, args.compression)
    
    # Verify the backup
    verify_backup(backup_file)
    
    # Cleanup old backups if requested
    if args.cleanup:
        cleanup_old_backups(args.backup_dir, args.cleanup)

if __name__ == "__main__":
    main()
