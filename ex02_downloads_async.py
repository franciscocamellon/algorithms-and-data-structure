import asyncio
import random
import time


class ArquivoMaliciosoError(Exception):
    """Lancada quando o usuario pede um arquivo bloqueado."""


async def baixar_arquivo(nome_arquivo: str) -> str:

    print(f"[INICIO] {nome_arquivo}")

    if nome_arquivo.lower() in {"virus.exe", "malware.bin"}:
        await asyncio.sleep(0.2)
        raise ArquivoMaliciosoError(
            f"Download de '{nome_arquivo}' bloqueado por seguranca."
        )

    duracao = random.uniform(1.0, 5.0)
    await asyncio.sleep(duracao)           # ponto de troca de contexto (I/O)

    print(f"[OK]{nome_arquivo} ({duracao:.2f}s)")
    return nome_arquivo


async def main() -> None:
    arquivos = [
        "relatorio.pdf",
        "filme.mp4",
        "musica.mp3",
        "virus.exe",
        "foto.jpg",
        "backup.zip",
        "codigo.tar.gz",
    ]

    t_ini = time.perf_counter()

    resultados = await asyncio.gather(
        *(baixar_arquivo(nome) for nome in arquivos),
        return_exceptions=True,
    )

    t_fim = time.perf_counter()

    baixados, falhas = [], []
    for nome, res in zip(arquivos, resultados):
        if isinstance(res, Exception):
            falhas.append((nome, res))
        else:
            baixados.append(res)

    print("\n===== RELATORIO FINAL =====")
    print(f"Tempo total: {t_fim - t_ini:.2f}s")
    print(f"Baixados ({len(baixados)}): {baixados}")
    if falhas:
        print("Falhas:")
        for nome, err in falhas:
            print(f"  - {nome}: {err}")


if __name__ == "__main__":
    asyncio.run(main())
