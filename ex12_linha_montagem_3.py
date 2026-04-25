"""
Exercicio 12 - Linha de Montagem (3 linhas) - solucao recursiva.

Generalizacao direta do problema de 2 linhas.

Notacao:
    NL     : numero de linhas (= 3 aqui).
    e[i]   : entrada na linha i          (i in 0..NL-1)
    x[i]   : saida da linha i
    a[i][j]: montagem na estacao j da linha i
    t[i][k][j]: transferencia da linha i para a linha k apos estacao j
               (t[i][i][j] = 0 por convencao)

Recorrencia:
    f(i, 0) = e[i] + a[i][0]
    f(i, j) = a[i][j] + min_{k in 0..NL-1} ( f(k, j-1) + t[k][i][j-1] )

Resposta:
    min_i ( f(i, n-1) + x[i] )

Complexidade sem memoizacao: O(NL^n).
Complexidade com memoizacao : O(NL^2 * n)  (cada subproblema avalia
    NL predecessores e existem NL * n subproblemas).
"""

from __future__ import annotations
import random
import sys
from functools import lru_cache
from typing import List, Tuple


NL = 3    # numero de linhas


def resolver_recursivo(
    e: List[int],
    x: List[int],
    a: List[List[int]],
    t: List[List[List[int]]],
) -> Tuple[int, List[Tuple[int, int]]]:
    n = len(a[0])

    @lru_cache(maxsize=None)
    def f(i: int, j: int) -> int:
        if j == 0:
            return e[i] + a[i][0]
        melhor = min(
            f(k, j - 1) + t[k][i][j - 1] for k in range(NL)
        )
        return a[i][j] + melhor

    # Escolhe a melhor linha final.
    totais = [f(i, n - 1) + x[i] for i in range(NL)]
    total = min(totais)
    linha_final = totais.index(total)

    # Reconstroi o caminho.
    caminho: List[Tuple[int, int]] = []
    i = linha_final
    for j in range(n - 1, -1, -1):
        caminho.append((i, j))
        if j == 0:
            break
        # Identifica qual 'k' foi usado.
        candidatos = [(f(k, j - 1) + t[k][i][j - 1], k) for k in range(NL)]
        _, k_anterior = min(candidatos)
        i = k_anterior
    caminho.reverse()
    return total, caminho


def gerar_instancia(n: int, seed: int = 0):
    random.seed(seed)
    e = [random.randint(1, 10) for _ in range(NL)]
    x = [random.randint(1, 10) for _ in range(NL)]
    a = [[random.randint(1, 20) for _ in range(n)] for _ in range(NL)]
    # t[i][k][j]: custo de transferir i -> k apos estacao j (j in 0..n-2).
    t = [[[0 if i == k else random.randint(1, 10) for _ in range(n - 1)]
          for k in range(NL)]
         for i in range(NL)]
    return e, x, a, t


if __name__ == "__main__":
    sys.setrecursionlimit(10_000)
    N = 20
    e, x, a, t = gerar_instancia(N, seed=7)

    print(f"e = {e}")
    print(f"x = {x}")
    for i in range(NL):
        print(f"a[{i}] = {a[i]}")

    total, caminho = resolver_recursivo(e, x, a, t)

    print(f"\nTempo minimo: {total}")
    print("Caminho (linha, estacao):")
    for linha, estacao in caminho:
        print(f"  S[{linha}][{estacao}]  (a = {a[linha][estacao]})")
