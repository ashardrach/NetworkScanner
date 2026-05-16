# NetworkScanner 🔍

A Python port scanner for network reconnaissance.

## Features
- Scan any IP address for open ports
- Identifies common services (HTTP, SSH, FTP, SMB, etc.)
- Saves timestamped scan reports to a text file
- Input validation and error handling

## Legal Warning
This tool is for authorized use only. Only scan systems
you own or have explicit written permission to scan.
Unauthorized scanning is illegal.

## How to Run
1. Make sure Python is installed
2. Clone this repository:
   git clone https://github.com/ashardrach/NetworkScanner.git
3. Run the scanner:
   python scanner.py
4. Enter target IP and port range when prompted

## Example Output
Target:    127.0.0.1
Ports:     1 - 1000
[OPEN] Port 135 - RPC
[OPEN] Port 445 - SMB
Total open ports: 2

## Skills Demonstrated
- Python socket programming
- Network fundamentals (IP, ports, protocols)
- File handling and report generation
- Input validation and error handling

## Built By
ashardrach — cybersecurity student learning ethical hacking.