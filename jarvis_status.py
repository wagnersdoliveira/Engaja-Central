import socket
import os

def check_port(host, port):
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.settimeout(2)
        try:
            s.connect((host, port))
            return True
        except:
            return False

def validate_jarvis():
    print("=== JARVIS SYSTEM CHECK ===")
    
    # 1. Pastas de Memória
    paths = ["memory/raw", "memory/wiki", "memory/logs"]
    for p in paths:
        status = "OK" if os.path.exists(p) else "MISSING"
        print(f"Pasta {p}: {status}")

    # 2. Conectividade OmniRoute
    ports = [20128, 20129]
    for port in ports:
        status = "OPEN" if check_port("localhost", port) else "CLOSED (Check if OmniRoute is running)"
        print(f"Porta OmniRoute {port}: {status}")

    # 3. Arquivos Core
    core_files = ["jarvis_core.py", "CLAUDE.md", "CONTEXTO.md"]
    for f in core_files:
        status = "OK" if os.path.exists(f) else "MISSING"
        print(f"Arquivo {f}: {status}")

if __name__ == "__main__":
    validate_jarvis()
