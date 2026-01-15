import socket
import sys

# A basic port scanner for educational purposes
def scan_port(ip, port):
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        s.settimeout(1)
        result = s.connect_ex((ip, port))
        if result == 0:
            print(f"Port {port}: OPEN")
        s.close()
    except:
        pass

if __name__ == "__main__":
    target = input("Enter IP to scan: ")
    # Scan common ports
    for p in [21, 22, 80, 443, 8080]:
        scan_port(target, p)
