"""Servidor UDP simples para a Questão 4."""

import argparse
import socket

BUFFER_SIZE = 1024


def iniciar_servidor(host: str, port: int, max_datagrams: int = 0) -> None:
    with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as server:
        server.bind((host, port))
        print(f"[UDP] Servidor ouvindo em {host}:{port}")
        recebidos = 0
        while True:
            data, addr = server.recvfrom(BUFFER_SIZE)
            recebidos += 1
            texto = data.decode("utf-8", errors="replace")
            print(f"[UDP] Datagrama de {addr}: {len(data)} bytes")
            resposta = f"UDP recebido: {len(data)} bytes | conteudo: {texto}"
            server.sendto(resposta.encode("utf-8"), addr)
            if max_datagrams > 0 and recebidos >= max_datagrams:
                print("[UDP] Limite de datagramas atendidos. Encerrando.")
                break


def main() -> None:
    parser = argparse.ArgumentParser(description="Servidor UDP da Questao 4")
    parser.add_argument("--host", default="0.0.0.0", help="use 0.0.0.0 no computador B")
    parser.add_argument("--port", type=int, default=8081)
    parser.add_argument("--max-datagrams", type=int, default=0, help="0 = infinito")
    args = parser.parse_args()
    iniciar_servidor(args.host, args.port, args.max_datagrams)


if __name__ == "__main__":
    main()
