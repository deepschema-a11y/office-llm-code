"""port_check.py - which common AI service ports answer on a host."""
import socket, sys

PORTS = {11434: "ollama", 8000: "vllm", 3000: "web ui", 8080: "web ui or llama.cpp"}

def open_ports(host, ports=PORTS, timeout=0.5):
    found = []
    for port, name in ports.items():
        with socket.socket() as s:
            s.settimeout(timeout)
            if s.connect_ex((host, port)) == 0:
                found.append((port, name))
    return found

if __name__ == "__main__":
    print(open_ports(sys.argv[1] if len(sys.argv) > 1 else "127.0.0.1"))
