"""
Exercicio 3 - QuickSort com analise de complexidade e benchmark.

Complexidade:
  - Melhor caso: O(n log n) - pivo sempre divide a lista ao meio.
  - Caso medio: O(n log n) - pivo aleatorio -> comportamento esperado.
  - Pior caso: O(n^2) - pivo sempre extremo (lista ordenada com pivo fixo no primeiro/ultimo).
  - Espaco: O(log n) - pilha de recursao balanceada.

Usamos pivo aleatorio para evitar o pior caso em entradas "ruins".
"""

import random
import time
from typing import List

import matplotlib.pyplot as plt


def quicksort(arr: List[int]) -> None:
    """Ordena in-place usando QuickSort com pivo aleatorio."""
    _qs(arr, 0, len(arr) - 1)


def _qs(arr: List[int], lo: int, hi: int) -> None:
    # Caso base: subarray de 0 ou 1 elemento ja esta ordenado.
    if lo >= hi:
        return
    p = _partition(arr, lo, hi)
    _qs(arr, lo, p - 1)
    _qs(arr, p + 1, hi)


def _partition(arr: List[int], lo: int, hi: int) -> int:
    """Particao estilo Lomuto com pivo aleatorio.

    Escolhe um indice aleatorio e move para o fim (pivo).
    Depois reorganiza de forma que:
        arr[lo..i]    <= pivo
        arr[i+1..hi]  >  pivo
    Retorna a posicao final do pivo.
    """
    idx = random.randint(lo, hi)
    arr[idx], arr[hi] = arr[hi], arr[idx]
    pivo = arr[hi]

    i = lo - 1
    for j in range(lo, hi):
        if arr[j] <= pivo:
            i += 1
            arr[i], arr[j] = arr[j], arr[i]

    arr[i + 1], arr[hi] = arr[hi], arr[i + 1]
    return i + 1


def benchmark() -> None:
    tamanhos = list(range(25, 1001, 25))
    tempos = []

    # Aumenta o limite de recursao para tamanhos maiores.
    import sys
    sys.setrecursionlimit(10000)

    for n in tamanhos:
        # Media de 5 execucoes para estabilizar a medida.
        total = 0.0
        for _ in range(5):
            dados = [random.randint(0, 10_000) for _ in range(n)]
            t0 = time.perf_counter()
            quicksort(dados)
            total += time.perf_counter() - t0
            assert dados == sorted(dados)
        tempos.append(total / 5)

    plt.figure(figsize=(9, 5))
    plt.plot(tamanhos, tempos, "o-", label="QuickSort medido")

    # Curva teorica n log n normalizada para comparacao visual.
    import math
    ref = [n * math.log2(n) for n in tamanhos]
    escala = tempos[-1] / ref[-1]
    plt.plot(tamanhos, [r * escala for r in ref], "--",
             label="c * n log n (teorico)")

    plt.xlabel("n (numero de elementos)")
    plt.ylabel("tempo (s)")
    plt.title("QuickSort - tempo medio por tamanho da entrada")
    plt.legend()
    plt.grid(True)
    plt.tight_layout()
    plt.savefig("ex03_quicksort.png", dpi=120)
    print("Grafico salvo em ex03_quicksort.png")


# Discussao:
#   O grafico medido segue de perto a curva c*n log n, confirmando o
#   comportamento esperado O(n log n) para listas aleatorias. Pequenas
#   oscilacoes vem do cache, do jitter do SO e da aleatoriedade do pivo.
#   Nao observamos o pior caso O(n^2) justamente porque o pivo aleatorio
#   torna esse cenario estatisticamente improvavel.

if __name__ == "__main__":
    benchmark()
