import socket
from datetime import datetime

# Common ports and their service names
common_ports = {
    21: "FTP",
    22: "SSH",
    23: "Telnet",
    25: "SMTP",
    53: "DNS",
    80: "HTTP",
    110: "POP3",
    135: "RPC",
    139: "NetBIOS",
    143: "IMAP",
    443: "HTTPS",
    445: "SMB",
    902: "VMware",
    912: "VMware",
    3306: "MySQL",
    3389: "RDP",
    5900: "VNC",
    8080: "HTTP-Alt",
    8443: "HTTPS-Alt",
}

def scan_port(target, port):
    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    sock.settimeout(1)
    result = sock.connect_ex((target, port))
    sock.close()
    return result == 0

def get_service(port):
    if port in common_ports:
        return common_ports[port]
    return "Unknown"

def save_report(target, start_port, end_port, timestamp, open_ports):
    filename = "scan_" + target.replace(".", "_") + ".txt"
    with open(filename, "a") as file:
        file.write("=" * 50 + "\n")
        file.write("Target:    " + target + "\n")
        file.write("Ports:     " + str(start_port) + " - " + str(end_port) + "\n")
        file.write("Scanned:   " + timestamp + "\n")
        file.write("=" * 50 + "\n")
        if len(open_ports) == 0:
            file.write("No open ports found.\n")
        else:
            for port, service in open_ports:
                file.write("[OPEN] Port " + str(port) + " - " + service + "\n")
        file.write("Total open ports: " + str(len(open_ports)) + "\n")
        file.write("=" * 50 + "\n\n")
    print("Report saved to: " + filename)

def scan_target(target, start_port, end_port):
    timestamp = str(datetime.now())

    print("\n" + "=" * 50)
    print("Target:    " + target)
    print("Ports:     " + str(start_port) + " - " + str(end_port))
    print("Started:   " + timestamp)
    print("=" * 50)

    open_ports = []

    for port in range(start_port, end_port + 1):
        if scan_port(target, port):
            service = get_service(port)
            open_ports.append((port, service))
            print("[OPEN] Port " + str(port) + " - " + service)

    print("=" * 50)
    print("Scan complete. " + str(len(open_ports)) + " open ports found.")
    print("=" * 50 + "\n")

    save_report(target, start_port, end_port, timestamp, open_ports)

def main():
    print("NetworkScanner — by ashardrach")
    print("For authorized use only.\n")

    target = input("Enter target IP: ").strip()

    try:
        start_port = int(input("Enter start port: "))
        end_port = int(input("Enter end port: "))
    except ValueError:
        print("Invalid port number. Please enter numbers only.")
        return

    if start_port < 1 or end_port > 65535 or start_port > end_port:
        print("Invalid port range. Use 1-65535.")
        return

    scan_target(target, start_port, end_port)

main()