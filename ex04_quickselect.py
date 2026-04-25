"""
Exercicio 4 - QuickSelect com analise de complexidade e benchmark.

QuickSelect encontra o k-esimo menor elemento sem ordenar a lista toda.

Complexidade:
  - Caso medio: O(n) - a cada passo recorre em ~n/2 elementos,
                             resultando em n + n/2 + n/4 + ... = 2n.
  - Pior caso: O(n^2) - pivo sempre pessimo (mitigado com pivo aleatorio).
  - Melhor caso: O(n) - já que precisamos pelo menos particionar uma vez.
  - Espaco: O(log n) - recursao (pode virar O(1) iterativo).
"""

import random
import time
from typing import List

import matplotlib.pyplot as plt


def quickselect(arr: List[int], k: int) -> int:
    """Retorna o k-ésimo menor elemento (0-indexado).

    Não preserva a ordem original da lista.
    """
    if not 0 <= k < len(arr):
        raise IndexError("k fora do intervalo")
    return _qs(arr, 0, len(arr) - 1, k)


def _qs(arr: List[int], lo: int, hi: int, k: int) -> int:
    # Caso base: subarray de 1 elemento.
    if lo == hi:
        return arr[lo]

    p = _partition(arr, lo, hi)

    # Chave do QuickSelect: recorrer em apenas UM dos lados.
    if k == p:
        return arr[p]
    elif k < p:
        return _qs(arr, lo, p - 1, k)
    else:
        return _qs(arr, p + 1, hi, k)


def _partition(arr: List[int], lo: int, hi: int) -> int:
    """Partição Lomuto com pivo aleatório (igual ao QuickSort)."""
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

    for n in tamanhos:
        total = 0.0
        for _ in range(10):
            dados = [random.randint(0, 10_000) for _ in range(n)]
            k = random.randint(0, n - 1)
            esperado = sorted(dados)[k]

            t0 = time.perf_counter()
            obtido = quickselect(dados[:], k)
            total += time.perf_counter() - t0
            assert obtido == esperado, (obtido, esperado)
        tempos.append(total / 10)

    plt.figure(figsize=(9, 5))
    plt.plot(tamanhos, tempos, "o-", label="QuickSelect medido")

    # Curva teorica linear O(n) normalizada.
    escala = tempos[-1] / tamanhos[-1]
    plt.plot(tamanhos, [n * escala for n in tamanhos], "--",
             label="c * n (teórico)")

    plt.xlabel("n (número de elementos)")
    plt.ylabel("tempo (s)")
    plt.title("QuickSelect - tempo médio por tamanho da entrada")
    plt.legend()
    plt.grid(True)
    plt.tight_layout()
    plt.savefig("ex04_quickselect.png", dpi=120)
    print("Gráfico salvo em ex04_quickselect.png")


# Discussao:
#   O grafico medido cresce aproximadamente linearmente em n, conforme
#   previsto pela analise teorica do caso medio O(n). Note que o tempo
#   e sensivelmente menor que o do QuickSort para o mesmo n - porque
#   QuickSelect descarta metade do trabalho a cada nivel da recursao.

if __name__ == "__main__":
    benchmark()
