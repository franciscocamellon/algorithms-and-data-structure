# Questao 3 - Sniffer local para validar que o conteudo sensivel nao aparece em texto claro.
# Requer: pip install pcapy-ng
# Linux: sudo python3 q3_tls_sniffer.py lo
# Windows: execute como administrador e informe a interface Npcap correta.

import string
import sys

try:
    import pcapy
except ImportError:
    print("Instale a dependencia com: pip install pcapy-ng")
    raise

PORT = 8443
PATTERNS = ["AUTH_TOKEN", "REBOOT_SERVER"]


def bytes_to_printable_text(payload):
    result = []
    printable = set(string.printable)
    for byte in payload:
        char = chr(byte)
        if char in printable and char not in "\r\n\t":
            result.append(char)
        else:
            result.append(".")
    return "".join(result)


def extract_tcp_payload(packet):
    # Considera Ethernet + IPv4 + TCP.
    # Ethernet: 14 bytes. Cabecalho IPv4 tem tamanho variavel em multiplos de 4 bytes.
    if len(packet) < 54:
        return b""

    eth_header_size = 14
    ip_start = eth_header_size
    ip_header_length = (packet[ip_start] & 0x0F) * 4
    protocol = packet[ip_start + 9]
    if protocol != 6:  # TCP
        return b""

    tcp_start = ip_start + ip_header_length
    tcp_header_length = ((packet[tcp_start + 12] >> 4) & 0x0F) * 4
    payload_start = tcp_start + tcp_header_length
    return packet[payload_start:]


def handle_packet(header, packet):
    payload = extract_tcp_payload(packet)
    if not payload:
        return

    text = bytes_to_printable_text(payload)
    found = any(pattern in text for pattern in PATTERNS)

    print(f"[+] Pacote TCP Capturado! Tamanho do payload: {len(payload)} bytes")
    print(f"[Dados Brutos do Payload]: {payload[:80]!r}")
    print(f"[Texto Convertido]: {text[:120]}")
    if found:
        print("[!] Alerta: padrao sensivel encontrado em texto claro.")
    else:
        print("[-] Padrao 'AUTH_TOKEN' NAO encontrado. Dados protegidos via TLS.")
    print("-" * 70)


def start_sniffer(interface):
    capture = pcapy.open_live(interface, 65536, 1, 1000)
    capture.setfilter(f"tcp port {PORT}")
    print(f"[*] Iniciando captura na interface {interface} (porta {PORT})...")
    capture.loop(0, handle_packet)


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Uso: sudo python3 q3_tls_sniffer.py <interface>")
        print("Exemplo Linux: sudo python3 q3_tls_sniffer.py lo")
        sys.exit(1)
    start_sniffer(sys.argv[1])
