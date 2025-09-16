#!/usr/bin/env python3
"""
recon.py - simple helper to parse nmap text output and optionally run nmap
Usage:
  1) Parse existing file:
     python3 scripts/recon.py --parse scan.txt
  2) Run a quick nmap scan and save:
     python3 scripts/recon.py --scan 192.168.56.101
"""

import subprocess
import argparse

def parse_nmap_text(filename):
    try:
        with open(filename, 'r') as f:
            for line in f:
                line = line.strip()
                if 'open' in line and '/' in line:
                    print(line)
    except FileNotFoundError:
        print(f"[!] File not found: {filename}")

def run_quick_nmap(target, outfile='scan.txt'):
    cmd = ['nmap', '-sC', '-sV', '-oN', outfile, target]
    print("[*] Running:", ' '.join(cmd))
    subprocess.run(cmd)

def main():
    parser = argparse.ArgumentParser(description="Small recon helper")
    parser.add_argument('--parse', help='Parse nmap text output file')
    parser.add_argument('--scan', help='Run quick nmap scan against target')
    args = parser.parse_args()

    if args.parse:
        parse_nmap_text(args.parse)
    elif args.scan:
        run_quick_nmap(args.scan)
    else:
        parser.print_help()

if __name__ == '__main__':
    main()
