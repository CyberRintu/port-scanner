import socket

def port_scanner(target, ports):
    print(f"Scanning target: {target}")
    for port in ports:
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        socket.setdefaulttimeout(1)
        result = sock.connect_ex((target, port))
        if result == 0:
            print(f"Port {port}: Open")
        else:
            print(f"Port {port}: Closed")
        sock.close()

target = input("Enter target IP: ")
ports = [21, 22, 80, 443, 8080]  # Common ports
port_scanner(target, ports)        
