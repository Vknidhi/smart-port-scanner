# Smart Port Scanner

A fast, multithreaded TCP port scanner built with Python. Scans target hosts for open ports, identifies running services, and performs banner grabbing — all from the command line with a clean, colored output.

Built to understand how port scanning works under the hood and how tools like Nmap function at a fundamental level.

---

## Features

- **Multithreaded Scanning** — Leverages Python's `threading` module to scan multiple ports concurrently for significantly faster results
- **Service Detection** — Automatically identifies common services (HTTP, SSH, FTP, etc.) running on open ports
- **Banner Grabbing** — Attempts to retrieve service banners for additional fingerprinting information
- **Custom Port Ranges** — Specify any start and end port to target exactly the range you need
- **Colored Output** — Uses `colorama` for a clean, color-coded terminal experience
- **Scan Summary** — Displays total open ports found and time taken after each scan

---

## Tech Stack

| Component | Technology |
|-----------|------------|
| Language | Python 3 |
| Networking | `socket` (stdlib) |
| Concurrency | `threading` (stdlib) |
| Terminal UI | `colorama` |

---

## Getting Started

### Prerequisites

- Python 3.6 or higher
- pip (Python package manager)

### Installation

1. **Clone the repository**

```bash
git clone https://github.com/Vknidhi/smart-port-scanner.git
cd smart-port-scanner
```

2. **Install dependencies**

```bash
pip install -r requirements.txt
```

### Usage

```bash
python scanner.py
```

You will be prompted to enter:
- **Target** — IP address or domain name (e.g., `192.168.1.1` or `example.com`)
- **Start Port** — Beginning of the port range to scan
- **End Port** — End of the port range to scan

### Example Output

```
====================================
        SMART PORT SCANNER
====================================

Enter the target IP or domain: scanme.nmap.org
Enter start port: 1
Enter end port: 100

Scanning Target: 45.33.32.156
Port Range: 1 - 100

[OPEN] Port 22 | Service: ssh | Banner: OpenSSH_6.6.1p1
[OPEN] Port 80 | Service: http | Banner: No Banner

========== Scan Summary ==========
Target: 45.33.32.156
Total Open Ports: 2
Time Taken: 1.23 seconds
Scanning Complete.
```

---

## Project Structure

```
smart-port-scanner/
├── scanner.py          # Main scanner script
├── requirements.txt    # Python dependencies
├── LICENSE             # MIT License
├── .gitignore          # Git ignore rules
└── README.md           # Project documentation
```

---

## How It Works

1. **DNS Resolution** — Resolves the target hostname to an IP address using `socket.gethostbyname()`
2. **Thread Spawning** — Creates a separate thread for each port in the specified range
3. **TCP Connect Scan** — Each thread attempts a TCP connection using `connect_ex()`
4. **Service Identification** — Looks up the service name for open ports via `getservbyport()`
5. **Banner Grabbing** — Reads up to 1024 bytes from the open socket to capture the service banner
6. **Results Summary** — Aggregates and displays all findings with timing statistics

---

## Disclaimer

This tool is intended for **educational purposes** and **authorized security testing only**. Always obtain proper authorization before scanning any network or system. Unauthorized port scanning may be illegal in your jurisdiction.

---

## License

This project is licensed under the [MIT License](LICENSE).

---

## Author

**Vignesh Kumar Nidhi**
- GitHub: [@Vknidhi](https://github.com/Vknidhi)
