# Questao 4 - Scanner ARP e detector de ARP spoofing
# Uso em rede propria/autorizada:
# sudo python3 q4_arp_detector.py --network 192.168.1.0/24 --gateway 192.168.1.1

import argparse
from collections import defaultdict

try:
    from scapy.all import ARP, Ether, srp, sniff
except ImportError:
    print("Instale a dependencia com: pip install scapy")
    raise


def scan_network(network_cidr, timeout=2):
    print(f"[Scanner] Enviando ARP Request para {network_cidr}...")
    packet = Ether(dst="ff:ff:ff:ff:ff:ff") / ARP(pdst=network_cidr)
    answered, _ = srp(packet, timeout=timeout, verbose=False)

    truth_table = {}
    for _, received in answered:
        ip = received.psrc
        mac = received.hwsrc.lower()
        truth_table[ip] = mac
        print(f"[Scanner] Host ativo: {ip:15s} -> {mac}")

    return truth_table


class ArpSpoofDetector:
    def __init__(self, truth_table, gateway_ip):
        self.truth_table = truth_table
        self.gateway_ip = gateway_ip
        self.gateway_mac = truth_table.get(gateway_ip)
        self.mac_to_ips = defaultdict(set)
        for ip, mac in truth_table.items():
            self.mac_to_ips[mac].add(ip)

    def analyze_packet(self, packet):
        if not packet.haslayer(ARP):
            return

        arp = packet[ARP]
        # ARP reply: op=2
        if arp.op != 2:
            return

        sender_ip = arp.psrc
        sender_mac = arp.hwsrc.lower()

        print(f"[ARP] Reply observado: {sender_ip} informa MAC {sender_mac}")

        # Regra 1: gateway mudou de MAC em relacao a tabela da verdade.
        if sender_ip == self.gateway_ip and self.gateway_mac and sender_mac != self.gateway_mac:
            print("[ALERTA] Possivel ARP Spoofing!")
            print(f"Gateway {self.gateway_ip} era {self.gateway_mac}, mas apareceu como {sender_mac}")

        # Regra 2: mesmo MAC respondendo por muitos IPs diferentes.
        self.mac_to_ips[sender_mac].add(sender_ip)
        if len(self.mac_to_ips[sender_mac]) >= 3:
            ips = ", ".join(sorted(self.mac_to_ips[sender_mac]))
            print("[ALERTA] MAC associado a multiplos IPs de forma suspeita.")
            print(f"MAC {sender_mac} responde por: {ips}")


def start_monitor(truth_table, gateway_ip, interface=None):
    detector = ArpSpoofDetector(truth_table, gateway_ip)
    print("[Monitor] Tabela da verdade carregada:")
    for ip, mac in truth_table.items():
        print(f"  {ip:15s} -> {mac}")
    print("[Monitor] Escutando pacotes ARP. Pressione Ctrl+C para parar.")

    sniff(filter="arp", prn=detector.analyze_packet, store=False, iface=interface)


def main():
    parser = argparse.ArgumentParser(description="Scanner ARP e detector de ARP spoofing")
    parser.add_argument("--network", required=True, help="Rede em formato CIDR. Ex.: 192.168.1.0/24")
    parser.add_argument("--gateway", required=True, help="IP do gateway. Ex.: 192.168.1.1")
    parser.add_argument("--interface", default=None, help="Interface de rede opcional")
    parser.add_argument("--scan-only", action="store_true", help="Apenas mapeia a rede e encerra")
    args = parser.parse_args()

    truth_table = scan_network(args.network)

    if args.gateway not in truth_table:
        print(f"[Aviso] Gateway {args.gateway} nao respondeu ao scan inicial.")
        print("Inclua o MAC real manualmente antes de confiar na deteccao.")

    if not args.scan_only:
        start_monitor(truth_table, args.gateway, args.interface)


if __name__ == "__main__":
    main()
