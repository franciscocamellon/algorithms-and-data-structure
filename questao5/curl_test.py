"""Executa um teste usando curl contra o servidor Telnet didático."""

import argparse
import shutil
import subprocess


def main() -> None:
    parser = argparse.ArgumentParser(description="Teste com curl telnet://host:porta")
    parser.add_argument("--host", default="127.0.0.1")
    parser.add_argument("--port", type=int, default=2323)
    args = parser.parse_args()

    if shutil.which("curl") is None:
        print("curl nao encontrado no sistema. Comando manual:")
        print(f"printf 'help\\nexit\\n' | curl telnet://{args.host}:{args.port}")
        return

    comando = ["curl", "--max-time", "5", f"telnet://{args.host}:{args.port}"]
    entrada = "help\nexit\n"
    resultado = subprocess.run(comando, input=entrada, text=True, capture_output=True, check=False)
    print("Comando executado:")
    print("printf 'help\\nexit\\n' | curl telnet://{}:{}".format(args.host, args.port))
    print("\nSaida do curl:")
    print(resultado.stdout.strip())
    if resultado.stderr.strip():
        print("\nMensagens do curl:")
        print(resultado.stderr.strip())


if __name__ == "__main__":
    main()
