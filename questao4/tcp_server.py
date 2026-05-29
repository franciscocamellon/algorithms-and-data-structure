"""Servidor TCP simples para a Questão 4."""

import argparse
import socket
import threading

BUFFER_SIZE = 1024


def atender_cliente(conn: socket.socket, addr) -> None:
    print(f"[TCP] Cliente conectado: {addr}")
    with conn:
        try:
            while True:
                data = conn.recv(BUFFER_SIZE)
                if not data:
                    print(f"[TCP] Cliente {addr} encerrou a conexao.")
                    break
                texto = data.decode("utf-8", errors="replace")
                resposta = f"TCP recebido: {len(data)} bytes | conteudo: {texto}"
                conn.sendall(resposta.encode("utf-8"))
        except ConnectionResetError:
            print(f"[TCP] Cliente {addr} caiu no meio da transmissao.")


def iniciar_servidor(host: str, port: int, max_clients: int = 0) -> None:
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as server:
        server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        server.bind((host, port))
        server.listen()
        print(f"[TCP] Servidor ouvindo em {host}:{port}")

        atendidos = 0
        while True:
            conn, addr = server.accept()
            atendidos += 1
            if max_clients > 0:
                atender_cliente(conn, addr)
                if atendidos >= max_clients:
                    print("[TCP] Limite de clientes atendidos. Encerrando.")
                    break
            else:
                thread = threading.Thread(target=atender_cliente, args=(conn, addr), daemon=True)
                thread.start()


def main() -> None:
    parser = argparse.ArgumentParser(description="Servidor TCP da Questao 4")
    parser.add_argument("--host", default="0.0.0.0", help="use 0.0.0.0 no computador B")
    parser.add_argument("--port", type=int, default=8080)
    parser.add_argument("--max-clients", type=int, default=0, help="0 = infinito")
    args = parser.parse_args()
    iniciar_servidor(args.host, args.port, args.max_clients)


if __name__ == "__main__":
    main()
