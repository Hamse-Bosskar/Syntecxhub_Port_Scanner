# Syntecxhub_Port_Scanner

# TCP Port Scanner
A multithreaded TCP port scanner built in Python for **Syntecxhub** Cyber Security Internship — **Week 1 (Project - 1)**. It prompts for a target IPv4 address and a port range, scans ports concurrently using `ThreadPoolExecutor`, reports **OPEN**, **CLOSED**, **TIMEOUT**, and **ERROR** states, and prints a final summary.
## Features

* **Interactive IP & Port Range Input:** Enter a target IPv4 address along with a custom start and end port (`1`–`65535`).
* **IPv4 Validation:** Validates input format before starting the scan.
* **Multithreaded Scanning:** Uses `concurrent.futures.ThreadPoolExecutor` with thread-safe console output (`threading.Lock`).
* **Detailed Status Reporting:** Displays `OPEN`, `CLOSED`, `TIMEOUT`, and `ERROR` statuses per port, followed by a scan summary.
* **Exception Handling:** Safely handles invalid inputs, socket timeouts, and OS/network errors.

## Requirements

* **Python 3.10+** (uses standard library modules only: `socket`, `threading`, `concurrent.futures` — no external dependencies required).

## Usage

Run the script from your terminal: bash
python Port_Scanner.py

```bash
python Port_Scanner.py

Enter Target IP (e.g., 127.0.0.1): 127.0.0.1
Enter Start Port (e.g., 1): 20
Enter End Port (e.g., 25): 25

Scanning 127.0.0.1 from port 20 to 25...

[CLOSED]  Port 20
[CLOSED]  Port 21
[OPEN]    Port 22
[CLOSED]  Port 23
[CLOSED]  Port 24
[CLOSED]  Port 25

--- Scan Summary ---
Open (1): [22]
Closed: 5
Timeouts: 0
Errors: 0
