# NetworkPortScannerGUI

A GUI-based cybersecurity and networking application that scans network ports, identifies running services, performs banner grabbing, and detects open ports using Python Socket Programming and Nmap integration.

The project provides real-time scanning results through an interactive dark-themed graphical interface and demonstrates practical implementation of networking, multithreading, and cybersecurity concepts.

---

## Features Included

- Open Port Detection
- Multi-threaded Port Scanning
- Service Enumeration
- Banner Grabbing
- Nmap Integration
- Service Version Detection
- GUI-Based Interface
- Real-Time Scan Output
- Dark-Themed Responsive UI
- User Input-Based Target Scanning

---

## Tech Stack

### Frontend / GUI
- CustomTkinter

### Backend
- Python

### Networking & Security
- Python Socket Programming
- Nmap
- Multithreading

---

## Tools & Platforms

- VS Code
- Python
- Nmap
- Git
- GitHub

---

## Project Structure

```bash
AdvancedNetworkPortScanner/
│
├── scanner_gui.py
└── README.md
```

---

## Features

- Scans open TCP ports
- Detects running services
- Performs banner grabbing
- Integrates Nmap for service/version detection
- Supports multi-threaded scanning for faster execution
- GUI-based cybersecurity dashboard
- Real-time scan results display
- User-friendly dark-themed interface

---

# How to Run Locally

## Step 1 — Clone Repository

```bash
git clone https://github.com/shivanianajipuram/NetworkPortScannerGUI.git
```

---

## Step 2 — Open Project Folder

```bash
cd NetworkPortScannerGUI
```

---

## Step 3 — Install Python Packages

```bash
pip install python-nmap customtkinter
```

---

## Step 4 — Install Nmap Software

Download and install Nmap from:
```bash
https://nmap.org/download.html
```
IMPORTANT:
During installation keep these checked:

- Nmap
- Npcap
- Zenmap

---

## Step 5 — Verify Nmap Installation

Run:

```bash
nmap --version
```

If installed correctly:

```bash
Nmap version 7.xx
```

---

## Step 6 — Run Local Test Server

Open terminal:

```bash
python -m http.server 8000
```

This creates a local HTTP service for testing, keep this command running

---

## Step 7 — Run Application

Open another terminal:
go to location and run this
```bash
python scanner_gui.py
```

---

# Sample Test Inputs and Expected Outputs

# Important Note

Different systems may produce different outputs.
## Test Case 1 — HTTP Server Detection

### Input

```text
Target IP : 127.0.0.1
Start Port: 7990
End Port  : 8010
```

### Expected Output

```text
[OPEN] Port 8000
Service : http
Product : SimpleHTTPServer
State   : open
```

---

## Test Case 2 — Localhost Scan

### Input

```text
Target IP : localhost
Start Port: 1
End Port  : 1000
```

### Expected Output

```text
Port 135 open
Port 445 open
Port 80 open
```

OR

```text
All ports closed
```

depending on the services running on the system.

---

## Test Case 3 — MySQL Port Scan

### Input

```text
Target IP : 127.0.0.1
Start Port: 3300
End Port  : 3310
```

### Expected Output

```text
Port    : 3306
Service : mysql
State   : open
```

OR

```text
Port    : 3306
Service : mysql
State   : closed
```

depending on whether MySQL service is running.

---



The scan results depend on:
- Operating System
- Firewall Settings
- Running Services
- Antivirus Restrictions
- Open/Closed Ports
- Installed Applications

Therefore, all computers may not generate the exact same scan results.

---

## Technologies Used

- Python
- Socket Programming
- Nmap
- CustomTkinter
- Multithreading
- Cybersecurity Fundamentals
- Networking Concepts

---

## Ethical Usage Notice

This project is developed strictly for educational and authorized testing purposes only. Unauthorized scanning of public systems or networks is prohibited.

---

## Resume Description

Developed a GUI-based advanced network port scanner using Python, Socket Programming, and Nmap integration to detect open ports, running services, and perform banner grabbing. Implemented multithreading, service enumeration, and real-time scan visualization in a cybersecurity-focused application.

---

## Future Enhancements

- Vulnerability Detection
- CVE Lookup Integration
- PDF Report Export
- Device Discovery
- OS Fingerprinting
- Packet Sniffing using Scapy
- Scan History Storage
- Flask Web Dashboard
