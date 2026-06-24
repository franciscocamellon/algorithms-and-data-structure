# Questao 3 - Cliente TLS seguro
# Em ambiente de teste com certificado autoassinado, a verificacao do certificado foi desabilitada.
# Em producao, use certificado emitido por CA confiavel e mantenha a verificacao ativa.

import socket
import ssl

HOST = "127.0.0.1"
PORT = 8443
MESSAGE = "AUTH_TOKEN:XYZ123:CMD:REBOOT_SERVER"


def start_client():
    context = ssl.create_default_context()
    context.check_hostname = False
    context.verify_mode = ssl.CERT_NONE

    raw_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

    with context.wrap_socket(raw_socket, server_hostname=HOST) as secure_socket:
        secure_socket.connect((HOST, PORT))
        print(f"[Cliente] Canal TLS estabelecido com {HOST}:{PORT}")
        print(f"[Cliente] Enviando mensagem sensivel: {MESSAGE}")
        secure_socket.sendall(MESSAGE.encode("utf-8"))
        response = secure_socket.recv(4096)
        print(f"[Cliente] Resposta do servidor: {response.decode('utf-8', errors='replace')}")


if __name__ == "__main__":
    start_client()
