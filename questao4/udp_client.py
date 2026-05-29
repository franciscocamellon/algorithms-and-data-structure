"""Cliente UDP simples para a Questão 4."""

import argparse
import socket

BUFFER_SIZE = 4096


def enviar_udp(host: str, port: int, message: str, timeout: float = 2.0) -> str:
    payload = message.encode("utf-8")
    with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as client:
        client.settimeout(timeout)
        client.sendto(payload, (host, port))
        try:
            resposta, _ = client.recvfrom(BUFFER_SIZE)
            return resposta.decode("utf-8", errors="replace")
        except socket.timeout:
            return "Sem resposta: em UDP o envio nao cria conexao e nao garante aviso de entrega."


def main() -> None:
    parser = argparse.ArgumentParser(description="Cliente UDP da Questao 4")
    parser.add_argument("--host", required=True, help="IP do computador B")
    parser.add_argument("--port", type=int, default=8081)
    parser.add_argument("--message", default="Ola via UDP")
    parser.add_argument("--timeout", type=float, default=2.0)
    args = parser.parse_args()
    print(enviar_udp(args.host, args.port, args.message, args.timeout))


if __name__ == "__main__":
    main()
