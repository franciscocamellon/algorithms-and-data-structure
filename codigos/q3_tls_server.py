# Questao 3 - Servidor TLS seguro
# Antes de executar, gere certificado autoassinado:
# openssl req -x509 -newkey rsa:2048 -keyout key.pem -out cert.pem -days 365 -nodes -subj "/CN=localhost"

import socket
import ssl

HOST = "0.0.0.0"
PORT = 8443
CERT_FILE = "cert.pem"
KEY_FILE = "key.pem"
BUFFER_SIZE = 4096


def start_server():
    context = ssl.SSLContext(ssl.PROTOCOL_TLS_SERVER)
    context.load_cert_chain(certfile=CERT_FILE, keyfile=KEY_FILE)

    server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server_socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    server_socket.bind((HOST, PORT))
    server_socket.listen(5)

    print(f"[Servidor] Aguardando conexoes TLS em {HOST}:{PORT}...")

    try:
        while True:
            client_socket, address = server_socket.accept()
            print(f"[Servidor] Cliente conectado: {address}")

            try:
                secure_socket = context.wrap_socket(client_socket, server_side=True)
                data = secure_socket.recv(BUFFER_SIZE)
                if data:
                    message = data.decode("utf-8", errors="replace")
                    print(f"[Servidor] Comando Seguro Recebido: {message}")
                    secure_socket.sendall(b"Comando recebido com seguranca via TLS.")
                secure_socket.close()
            except ssl.SSLError as error:
                print(f"[Servidor] Erro TLS: {error}")
    except KeyboardInterrupt:
        print("\n[Servidor] Encerrado pelo usuario.")
    finally:
        server_socket.close()


if __name__ == "__main__":
    start_server()
