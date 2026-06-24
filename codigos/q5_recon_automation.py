# Questao 5 - Automacao de reconhecimento autorizado com DNSRecon e Nmap
# Uso recomendado em laboratorio ou alvos explicitamente autorizados:
# python3 q5_recon_automation.py --dns-target zonetransfer.me --scan-target scanme.nmap.org
# Para outros alvos, informe --i-have-authorization.

import argparse
import json
import re
import subprocess
import sys
from datetime import datetime

SAFE_TARGETS = {"scanme.nmap.org", "zonetransfer.me", "localhost", "127.0.0.1"}


def is_safe_target(target):
    lowered = target.lower()
    if lowered in SAFE_TARGETS:
        return True
    if lowered.startswith("127.") or lowered.startswith("localhost"):
        return True
    return False


def check_authorization(dns_target, scan_target, authorized):
    if authorized:
        return
    if is_safe_target(dns_target) and is_safe_target(scan_target):
        return
    print("[ERRO] Por seguranca, este script so executa automaticamente contra alvos de teste")
    print("       como scanme.nmap.org, zonetransfer.me ou localhost.")
    print("       Para um ambiente proprio/autorizado, use --i-have-authorization.")
    sys.exit(1)


def run_command(command):
    try:
        completed = subprocess.run(
            command,
            capture_output=True,
            text=True,
            timeout=120,
            check=False,
        )
        return completed.stdout + completed.stderr
    except FileNotFoundError:
        return f"Ferramenta nao encontrada: {command[0]}"
    except subprocess.TimeoutExpired:
        return "Comando interrompido por timeout."


def parse_dnsrecon_output(output):
    records = []
    # Padrao simples para capturar linhas com tipos DNS comuns.
    for line in output.splitlines():
        upper = line.upper()
        if any(token in upper for token in [" A ", " AAAA ", " MX ", " NS ", " TXT "]):
            records.append(line.strip())
    return records[:80]


def run_dnsrecon(target, wordlist=None):
    print(f"[DNSRecon] Coletando registros padrao de {target}...")
    std_command = ["dnsrecon", "-d", target, "-t", "std"]
    std_output = run_command(std_command)

    brute_output = ""
    if wordlist:
        print(f"[DNSRecon] Brute force de subdominios com wordlist: {wordlist}")
        brute_command = ["dnsrecon", "-d", target, "-t", "brt", "-D", wordlist]
        brute_output = run_command(brute_command)

    return {
        "target": target,
        "standard_records": parse_dnsrecon_output(std_output),
        "raw_standard_output": std_output[:5000],
        "raw_bruteforce_output": brute_output[:5000],
    }


def run_nmap_scan(target, script_category="discovery"):
    print(f"[Nmap] Escaneando {target} com top 100 portas, -sV e NSE {script_category}...")
    try:
        import nmap
    except ImportError:
        return {
            "target": target,
            "error": "Biblioteca python-nmap nao instalada. Use: pip install python-nmap",
            "hosts": [],
        }

    scanner = nmap.PortScanner()
    arguments = f"-sV --top-ports 100 --script {script_category} -Pn"
    try:
        scanner.scan(hosts=target, arguments=arguments)
    except Exception as error:
        return {"target": target, "error": str(error), "hosts": []}

    hosts = []
    for host in scanner.all_hosts():
        host_data = {
            "host": host,
            "hostname": scanner[host].hostname(),
            "state": scanner[host].state(),
            "ports": [],
        }
        for proto in scanner[host].all_protocols():
            for port in sorted(scanner[host][proto].keys()):
                port_data = scanner[host][proto][port]
                scripts = port_data.get("script", {})
                host_data["ports"].append({
                    "port": port,
                    "protocol": proto,
                    "state": port_data.get("state", "unknown"),
                    "service": port_data.get("name", ""),
                    "product": port_data.get("product", ""),
                    "version": port_data.get("version", ""),
                    "scripts": scripts,
                })
        hosts.append(host_data)

    return {"target": target, "arguments": arguments, "hosts": hosts}


def print_summary(report):
    print("=" * 58)
    print("RELATORIO AUTOMATIZADO DE SUPERFICIE DE ATAQUE")
    print("=" * 58)
    print(f"[+] Alvo DNS analisado: {report['dns']['target']}")
    print(f"[+] Alvo Nmap analisado: {report['nmap']['target']}")

    print("\n[1] RESULTADOS DNS (dnsrecon):")
    records = report["dns"].get("standard_records", [])
    if records:
        for record in records[:20]:
            print(f"- {record}")
    else:
        print("- Nenhum registro estruturado extraido ou dnsrecon indisponivel.")

    print("\n[2] RESULTADOS DA VARREDURA (Nmap + NSE):")
    if report["nmap"].get("error"):
        print(f"- Erro: {report['nmap']['error']}")
        return

    for host in report["nmap"].get("hosts", []):
        print("-" * 46)
        print(f"Hospedeiro: {host['host']} ({host.get('hostname') or 'sem hostname'})")
        print("-" * 46)
        for port in host.get("ports", []):
            service = " ".join([port.get("product", ""), port.get("version", "")]).strip()
            print(f"Porta: {port['port']}/{port['protocol']} -> {port['state'].upper()} | {port['service']} {service}")
            for script_name, script_output in port.get("scripts", {}).items():
                clean_output = re.sub(r"\s+", " ", script_output).strip()
                print(f"  [NSE {script_name}]: {clean_output[:180]}")


def main():
    parser = argparse.ArgumentParser(description="Reconhecimento autorizado com DNSRecon e Nmap")
    parser.add_argument("--dns-target", default="zonetransfer.me")
    parser.add_argument("--scan-target", default="scanme.nmap.org")
    parser.add_argument("--wordlist", default=None)
    parser.add_argument("--script-category", default="discovery", choices=["discovery", "vuln"])
    parser.add_argument("--output", default="relatorio_recon.json")
    parser.add_argument("--i-have-authorization", action="store_true")
    args = parser.parse_args()

    check_authorization(args.dns_target, args.scan_target, args.i_have_authorization)

    report = {
        "generated_at": datetime.now().isoformat(timespec="seconds"),
        "authorization_notice": "Executar somente em laboratorio, alvo proprio ou alvo autorizado.",
        "dns": run_dnsrecon(args.dns_target, args.wordlist),
        "nmap": run_nmap_scan(args.scan_target, args.script_category),
    }

    with open(args.output, "w", encoding="utf-8") as file:
        json.dump(report, file, indent=2, ensure_ascii=False)

    print_summary(report)
    print(f"\n[+] Arquivo contendo o log completo salvo em: {args.output}")


if __name__ == "__main__":
    main()
