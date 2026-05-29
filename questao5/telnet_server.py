"""Servidor Telnet didático para a Questão 5.

Por segurança, este servidor NAO executa qualquer comando livre do sistema.
Ele simula um terminal remoto com comandos permitidos.
"""

import argparse
import datetime as dt
import os
import socket
import threading
from typing import Callable

PROMPT = "tp4> "


def executar_comando(comando: str) -> str:
    comando = comando.strip()
    if not comando:
        return ""

    partes = comando.split(maxsplit=1)
    nome = partes[0].lower()
    argumento = partes[1] if len(partes) > 1 else ""

    if nome == "help":
        return "Comandos: help, echo <texto>, time, pwd, ls, whoami, exit"
    if nome == "echo":
        return argumento
    if nome == "time":
        return dt.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    if nome == "pwd":
        return os.getcwd()
    if nome == "ls":
        return "\n".join(sorted(os.listdir(".")))
    if nome == "whoami":
        return os.environ.get("USER") or os.environ.get("USERNAME") or "usuario"
    if nome == "exit":
        return "bye"

    return f"Comando nao permitido: {nome}. Digite help."


def atender_cliente(conn: socket.socket, addr) -> None:
    print(f"[TELNET] Cliente conectado: {addr}")
    with conn:
        conn.sendall(("Servidor Telnet didatico do TP4\n" + PROMPT).encode("utf-8"))
        buffer = b""
        while True:
            data = conn.recv(1024)
            if not data:
                print(f"[TELNET] Cliente {addr} desconectou.")
                break
            buffer += data
            while b"\n" in buffer:
                linha, buffer = buffer.split(b"\n", 1)
                comando = linha.decode("utf-8", errors="replace").strip()
                saida = executar_comando(comando)
                conn.sendall((saida + "\n").encode("utf-8"))
                if comando.lower() == "exit":
                    return
                conn.sendall(PROMPT.encode("utf-8"))


def iniciar_servidor(host: str, port: int, max_clients: int = 0) -> None:
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as server:
        server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        server.bind((host, port))
        server.listen()
        print(f"[TELNET] Servidor ouvindo em {host}:{port}")
        atendidos = 0
        while True:
            conn, addr = server.accept()
            atendidos += 1
            if max_clients > 0:
                atender_cliente(conn, addr)
                if atendidos >= max_clients:
                    print("[TELNET] Limite de clientes atendidos. Encerrando.")
                    break
            else:
                thread = threading.Thread(target=atender_cliente, args=(conn, addr), daemon=True)
                thread.start()


def main() -> None:
    parser = argparse.ArgumentParser(description="Servidor Telnet didatico do TP4")
    parser.add_argument("--host", default="0.0.0.0", help="use 0.0.0.0 no computador B")
    parser.add_argument("--port", type=int, default=2323)
    parser.add_argument("--max-clients", type=int, default=0, help="0 = infinito")
    args = parser.parse_args()
    iniciar_servidor(args.host, args.port, args.max_clients)


if __name__ == "__main__":
    main()
