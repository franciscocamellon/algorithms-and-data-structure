"""Demonstração local da Questão 5 usando 127.0.0.1."""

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
    print("Demo local Telnet - Questao 5")
    server = subprocess.Popen(
        [PYTHON, str(BASE / "telnet_server.py"), "--host", "127.0.0.1", "--port", "12323", "--max-clients", "2"],
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
        text=True,
    )
    time.sleep(0.4)

    print("\nCliente Telnet proprio:")
    print(rodar([PYTHON, str(BASE / "telnet_client.py"), "--host", "127.0.0.1", "--port", "12323", "--commands", "help;time;echo teste via telnet;exit"]))

    print("\nTeste com curl:")
    print(rodar([PYTHON, str(BASE / "curl_test.py"), "--host", "127.0.0.1", "--port", "12323"]))

    out, _ = server.communicate(timeout=8)
    print("\nLog do servidor Telnet:")
    print(out.strip())


if __name__ == "__main__":
    main()
