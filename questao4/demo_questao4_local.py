"""Demonstração local da Questão 4 usando 127.0.0.1.
Em dois computadores, substitua 127.0.0.1 pelo IP do computador B.
"""

import subprocess
import sys
import time
from pathlib import Path

BASE = Path(__file__).resolve().parent
PYTHON = sys.executable


def rodar(cmd):
    resultado = subprocess.run(cmd, text=True, capture_output=True, check=False)
    return resultado.stdout.strip() or resultado.stderr.strip()


def main() -> None:
    print("Demo local TCP/UDP - Questao 4")

    tcp_server = subprocess.Popen(
        [PYTHON, str(BASE / "tcp_server.py"), "--host", "127.0.0.1", "--port", "18080", "--max-clients", "3"],
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
        text=True,
    )
    time.sleep(0.4)
    print("\nTCP normal:")
    print(rodar([PYTHON, str(BASE / "tcp_client.py"), "--host", "127.0.0.1", "--port", "18080", "--message", "mensagem normal"] ))
    print("\nTCP string vazia representada por quebra de linha:")
    print(rodar([PYTHON, str(BASE / "tcp_client.py"), "--host", "127.0.0.1", "--port", "18080", "--message", ""] ))
    print("\nTCP mensagem maior que 1024 bytes:")
    print(rodar([PYTHON, str(BASE / "tcp_client.py"), "--host", "127.0.0.1", "--port", "18080", "--message", "X" * 2048] )[:180] + "...")
    tcp_out, _ = tcp_server.communicate(timeout=5)
    print("\nLog do servidor TCP:")
    print(tcp_out.strip())

    udp_server = subprocess.Popen(
        [PYTHON, str(BASE / "udp_server.py"), "--host", "127.0.0.1", "--port", "18081", "--max-datagrams", "2"],
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
        text=True,
    )
    time.sleep(0.4)
    print("\nUDP normal:")
    print(rodar([PYTHON, str(BASE / "udp_client.py"), "--host", "127.0.0.1", "--port", "18081", "--message", "mensagem normal udp"] ))
    print("\nUDP mensagem maior que 1024 bytes:")
    print(rodar([PYTHON, str(BASE / "udp_client.py"), "--host", "127.0.0.1", "--port", "18081", "--message", "Y" * 2048] )[:180] + "...")
    udp_out, _ = udp_server.communicate(timeout=5)
    print("\nLog do servidor UDP:")
    print(udp_out.strip())

    print("\nUDP sem servidor ligado:")
    print(rodar([PYTHON, str(BASE / "udp_client.py"), "--host", "127.0.0.1", "--port", "18082", "--message", "alguem ai?", "--timeout", "0.5"] ))


if __name__ == "__main__":
    main()
