import socket
import threading
import time
from colorama import Fore, init

init()

print(Fore.CYAN + """
====================================
        SMART PORT SCANNER
====================================
""")

target = input("Enter the target IP or domain: ")

start_port = int(input("Enter start port: "))
end_port = int(input("Enter end port: "))

target_ip = socket.gethostbyname(target)

print(Fore.YELLOW + f"\nScanning Target: {target_ip}")
print(Fore.YELLOW + f"Port Range: {start_port} - {end_port}\n")

open_ports = []

start_time = time.time()

def scan_port(port):
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

    s.settimeout(1)

    result = s.connect_ex((target_ip, port))

    if result == 0:

        try:
            service = socket.getservbyport(port)
        except:
            service = "Unknown"

        try:
            banner = s.recv(1024).decode().strip()
        except:
            banner = "No Banner"

        print(Fore.GREEN + f"[OPEN] Port {port} | Service: {service} | Banner: {banner}")

        open_ports.append(port)

    s.close()

threads = []

for port in range(start_port, end_port + 1):

    thread = threading.Thread(target=scan_port, args=(port,))

    thread.start()

    threads.append(thread)

for thread in threads:
    thread.join()

end_time = time.time()

print(Fore.CYAN + "\n========== Scan Summary ==========")
print(Fore.CYAN + f"Target: {target_ip}")
print(Fore.CYAN + f"Total Open Ports: {len(open_ports)}")
print(Fore.CYAN + f"Time Taken: {round(end_time - start_time, 2)} seconds")
print(Fore.CYAN + "Scanning Complete.")