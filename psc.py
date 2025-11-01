import socket
import threading

# Target host and ports to scan
target = "127.0.0.1"
ports_to_scan = range(1, 1025)  # Common ports 1-1024

# Lock for thread-safe printing
print_lock = threading.Lock()

def scan_port(port):
    try:
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.settimeout(1)
        result = sock.connect_ex((target, port))
        if result == 0:
            with print_lock:
                print(f"[+] Port {port} is open")
        sock.close()
    except Exception as e:
        pass

# Start threads
def main():
    threads = []
    for port in ports_to_scan:
        t = threading.Thread(target=scan_port, args=(port,))
        threads.append(t)
        t.start()

    for thread in threads:
        thread.join()

if __name__ == "__main__":
    main()
