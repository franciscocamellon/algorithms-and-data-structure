"""
Exercicio 7 - Tamanho total de uma pasta via recursao.

Uma pasta e um dicionario cujos valores sao:
    - int  -> tamanho de um arquivo em bytes (folha da recursao)
    - dict -> subpasta (recursao)

A funcao visita todas as folhas e soma os tamanhos.
"""

from __future__ import annotations
from typing import Dict, Union

Arvore = Dict[str, Union[int, "Arvore"]]


def tamanho_total(pasta: Arvore) -> int:
    """Retorna a soma dos tamanhos de todos os arquivos."""
    total = 0
    for nome, conteudo in pasta.items():
        if isinstance(conteudo, dict):
            # Subpasta -> desce na recursao.
            total += tamanho_total(conteudo)
        else:
            # Arquivo (int) -> folha da arvore.
            total += conteudo
    return total


def tamanho_detalhado(pasta: Arvore, prefixo: str = "") -> int:
    """Como tamanho_total, mas imprime cada pasta com seu tamanho."""
    soma = 0
    for nome, conteudo in pasta.items():
        if isinstance(conteudo, dict):
            sub = tamanho_detalhado(conteudo, prefixo + "  ")
            print(f"{prefixo}[{nome}] = {sub} bytes")
            soma += sub
        else:
            print(f"{prefixo}{nome} = {conteudo} bytes")
            soma += conteudo
    return soma


if __name__ == "__main__":
    sistema_arquivos: Arvore = {
        "Documentos": {
            "Trabalho": {"projeto1.pdf": 500, "projeto2.pdf": 300},
            "Pessoal": {"receitas.txt": 10},
        },
        "Imagens": {
            "Ferias": {"foto1.jpg": 2000, "foto2.jpg": 3000},
            "logo.png": 150,
        },
        "README.txt": 5,
    }

    print(f"Tamanho total: {tamanho_total(sistema_arquivos)} bytes\n")
    print("Detalhado:")
    total = tamanho_detalhado(sistema_arquivos)
    print(f"\nTOTAL = {total} bytes")
