"""
Exercicio 11 - Linha de Montagem (2 linhas) - solucao recursiva.

Notacao:
    e[i]       : tempo de entrada na linha i.
    x[i]       : tempo de saida da linha i.
    a[i][j]    : tempo de montagem na estacao j da linha i.
    t[i][j]    : tempo para transferir da linha i para a outra apos
                 a estacao j.
    i in {0, 1}, j in {0, ..., n-1}

Recorrencia (tempo minimo para *chegar* na estacao j da linha i):
    f(0, 0) = e[0] + a[0][0]
    f(1, 0) = e[1] + a[1][0]
    f(i, j) = a[i][j] + min( f(i,     j-1),
                             f(1 - i, j-1) + t[1 - i][j-1] )

Resposta final:
    min( f(0, n-1) + x[0], f(1, n-1) + x[1] )

Complexidade sem memoizacao: O(2^n).
Complexidade com memoizacao : O(n).
"""

from __future__ import annotations
import random
import sys
from functools import lru_cache
from typing import List, Tuple


def resolver_recursivo(
    e: List[int],
    x: List[int],
    a: List[List[int]],
    t: List[List[int]],
) -> Tuple[int, List[Tuple[int, int]]]:
    """Resolve o problema recursivamente e reconstroi o caminho.

    Retorna (tempo_total, caminho) onde caminho e uma lista de
    (linha, estacao) na ordem de visita.
    """
    n = len(a[0])

    # Memoiza tempo minimo para chegar em (linha, estacao).
    @lru_cache(maxsize=None)
    def f(i: int, j: int) -> int:
        if j == 0:
            return e[i] + a[i][0]
        ficar = f(i, j - 1)
        trocar = f(1 - i, j - 1) + t[1 - i][j - 1]
        return a[i][j] + min(ficar, trocar)

    # Escolhe linha final.
    total0 = f(0, n - 1) + x[0]
    total1 = f(1, n - 1) + x[1]
    if total0 <= total1:
        total, linha_final = total0, 0
    else:
        total, linha_final = total1, 1

    # Reconstroi o caminho de tras para frente.
    caminho: List[Tuple[int, int]] = []
    i = linha_final
    for j in range(n - 1, -1, -1):
        caminho.append((i, j))
        if j == 0:
            break
        ficar = f(i, j - 1)
        trocar = f(1 - i, j - 1) + t[1 - i][j - 1]
        if trocar < ficar:
            i = 1 - i   # na iteracao anterior estava na outra linha
    caminho.reverse()
    return total, caminho


def gerar_instancia(n: int, seed: int = 0):
    random.seed(seed)
    e = [random.randint(1, 10) for _ in range(2)]
    x = [random.randint(1, 10) for _ in range(2)]
    a = [[random.randint(1, 20) for _ in range(n)] for _ in range(2)]
    # t[i][j] definido para j in 0..n-2 (so faz sentido ate a penultima).
    t = [[random.randint(1, 10) for _ in range(n - 1)] for _ in range(2)]
    return e, x, a, t


if __name__ == "__main__":
    sys.setrecursionlimit(10_000)
    N = 20
    e, x, a, t = gerar_instancia(N, seed=42)

    print(f"e = {e}")
    print(f"x = {x}")
    for i in range(2):
        print(f"a[{i}] = {a[i]}")
    for i in range(2):
        print(f"t[{i}] = {t[i]}")

    total, caminho = resolver_recursivo(e, x, a, t)

    print(f"\nTempo minimo: {total}")
    print("Caminho (linha, estacao):")
    for linha, estacao in caminho:
        print(f"  S[{linha}][{estacao}]  (a = {a[linha][estacao]})")
