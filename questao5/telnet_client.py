"""Cliente Telnet didático para a Questão 5."""

import argparse
import socket
from typing import Iterable

PROMPT = b"tp4> "


def ler_disponivel(sock: socket.socket, timeout: float = 1.0) -> str:
    sock.settimeout(timeout)
    dados = b""
    try:
        while True:
            parte = sock.recv(4096)
            if not parte:
                break
            dados += parte
            if PROMPT in dados or dados.endswith(b"bye\n"):
                break
    except socket.timeout:
        pass
    return dados.decode("utf-8", errors="replace")


def executar_comandos(host: str, port: int, comandos: Iterable[str]) -> str:
    saidas = []
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as client:
        client.connect((host, port))
        saidas.append(ler_disponivel(client))
        for comando in comandos:
            client.sendall((comando + "\n").encode("utf-8"))
            saidas.append(f"$ {comando}\n")
            saidas.append(ler_disponivel(client))
            if comando.strip().lower() == "exit":
                break
    return "".join(saidas)


def main() -> None:
    parser = argparse.ArgumentParser(description="Cliente Telnet didatico do TP4")
    parser.add_argument("--host", required=True, help="IP do computador B")
    parser.add_argument("--port", type=int, default=2323)
    parser.add_argument("--commands", help="comandos separados por ponto e virgula")
    args = parser.parse_args()

    if args.commands:
        comandos = [c.strip() for c in args.commands.split(";") if c.strip()]
        print(executar_comandos(args.host, args.port, comandos))
        return

    print("Digite comandos. Use 'exit' para sair.")
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as client:
        client.connect((args.host, args.port))
        print(ler_disponivel(client), end="")
        while True:
            comando = input()
            client.sendall((comando + "\n").encode("utf-8"))
            resposta = ler_disponivel(client)
            print(resposta, end="")
            if comando.strip().lower() == "exit":
                break


if __name__ == "__main__":
    main()
