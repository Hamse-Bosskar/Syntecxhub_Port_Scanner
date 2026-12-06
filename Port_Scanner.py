from concurrent.futures import ThreadPoolExecutor, as_completed
import socket
import threading

print_lock = threading.Lock()


def scan_port(ip: str, port: int, timeout: float = 0.5) -> tuple[int, str]:
  try:
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
      sock.settimeout(timeout)
      result = sock.connect_ex((ip, port))
      if result == 0:
        return (port, "OPEN")
      return (port, "CLOSED")
  except socket.timeout:
    return (port, "TIMEOUT")
  except OSError:
    return (port, "ERROR")


def main() -> None:
  target_ip = input("Enter Target IP (e.g., 127.0.0.1): ").strip()

  try:
    socket.inet_aton(target_ip)
  except socket.error:
    print("Invalid IP address. Please enter a valid IPv4 address.")
    return

  try:
    start_port = int(input("Enter Start Port (e.g., 1): ").strip())
    end_port = int(input("Enter End Port (e.g., 1024): ").strip())
  except ValueError:
    print("Invalid input. Please enter integer values for both ports.")
    return

  if not (1 <= start_port <= 65535) or not (1 <= end_port <= 65535):
    print("Ports must be between 1 and 65535.")
    return

  if start_port > end_port:
    print("Start port cannot be greater than end port.")
    return

  print(f"\nScanning {target_ip} from port {start_port} to {end_port}...\n")

  open_ports: list[int] = []
  closed_count = 0
  timeout_count = 0
  error_count = 0

  with ThreadPoolExecutor(max_workers=100) as executor:
    futures = {
        executor.submit(scan_port, target_ip, port): port
        for port in range(start_port, end_port + 1)
    }

    for future in as_completed(futures):
      port, status = future.result()
      with print_lock:
        if status == "OPEN":
          open_ports.append(port)
          print(f"[OPEN]    Port {port}")
        elif status == "CLOSED":
          closed_count += 1
          print(f"[CLOSED]  Port {port}")
        elif status == "TIMEOUT":
          timeout_count += 1
          print(f"[TIMEOUT] Port {port}")
        else:
          error_count += 1
          print(f"[ERROR]   Port {port}")

  open_ports.sort()
  print("\n--- Scan Summary ---")
  print(f"Open ({len(open_ports)}): {open_ports if open_ports else 'None'}")
  print(f"Closed: {closed_count}")
  print(f"Timeouts: {timeout_count}")
  print(f"Errors: {error_count}")


if __name__ == "__main__":
  main()