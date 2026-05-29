"""Cliente TCP simples para a Questão 4."""

import argparse
import socket

BUFFER_SIZE = 4096


def enviar_tcp(host: str, port: int, message: str) -> str:
    # Em TCP, enviar payload vazio real equivale a nao enviar dados. Para testar
    # uma "string vazia", este cliente envia uma quebra de linha.
    payload = message.encode("utf-8") if message else b"\n"
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as client:
        client.connect((host, port))
        client.sendall(payload)
        resposta = client.recv(BUFFER_SIZE)
        return resposta.decode("utf-8", errors="replace")


def main() -> None:
    parser = argparse.ArgumentParser(description="Cliente TCP da Questao 4")
    parser.add_argument("--host", required=True, help="IP do computador B")
    parser.add_argument("--port", type=int, default=8080)
    parser.add_argument("--message", default="Ola via TCP")
    args = parser.parse_args()
    print(enviar_tcp(args.host, args.port, args.message))


if __name__ == "__main__":
    main()
