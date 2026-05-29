"""
Questão 3 - Labirinto representado como grafo.

A representação usa vértices nos pontos de decisão/passagem do labirinto.
DFS usa pilha. BFS usa fila.
"""

from collections import deque
from typing import Dict, List, Tuple

Grafo = Dict[str, List[str]]


def adicionar_aresta(grafo: Grafo, a: str, b: str) -> None:
    grafo.setdefault(a, []).append(b)
    grafo.setdefault(b, []).append(a)


def construir_grafo_labirinto() -> Tuple[Grafo, Dict[str, Tuple[int, int]]]:
    # Coordenadas aproximadas apenas para documentar onde ficaria cada decisão.
    posicoes = {
        "Entrada": (0, 1),
        "A": (1, 1),
        "B": (1, 4),
        "C": (3, 1),
        "D": (3, 4),
        "E": (5, 4),
        "F": (7, 4),
        "G": (7, 7),
        "H": (5, 7),
        "I": (2, 7),
        "J": (2, 10),
        "K": (4, 10),
        "L": (6, 10),
        "M": (8, 10),
        "N": (8, 12),
        "O": (6, 12),
        "P": (4, 12),
        "Q": (2, 12),
        "R": (1, 13),
        "Saida": (0, 13),
    }

    grafo: Grafo = {}
    arestas = [
        ("Entrada", "A"),
        ("A", "B"),
        ("A", "C"),
        ("B", "D"),
        ("C", "D"),
        ("D", "E"),
        ("E", "F"),
        ("F", "G"),
        ("G", "H"),
        ("H", "I"),
        ("I", "J"),
        ("J", "Q"),
        ("Q", "R"),
        ("R", "Saida"),
        # Caminhos alternativos e becos/voltas do labirinto
        ("D", "I"),
        ("J", "K"),
        ("K", "L"),
        ("L", "M"),
        ("M", "N"),
        ("N", "O"),
        ("O", "P"),
        ("P", "Q"),
        ("E", "H"),
        ("F", "L"),
        ("C", "H"),
    ]

    for a, b in arestas:
        adicionar_aresta(grafo, a, b)

    return grafo, posicoes


def reconstruir_caminho(pais: Dict[str, str], inicio: str, fim: str) -> List[str]:
    if fim not in pais and inicio != fim:
        return []
    atual = fim
    caminho = [atual]
    while atual != inicio:
        atual = pais[atual]
        caminho.append(atual)
    caminho.reverse()
    return caminho


def dfs(grafo: Grafo, inicio: str, fim: str) -> Tuple[List[str], List[str]]:
    pilha = [inicio]
    visitados = set()
    ordem = []
    pais: Dict[str, str] = {}

    while pilha:
        atual = pilha.pop()
        if atual in visitados:
            continue

        visitados.add(atual)
        ordem.append(atual)

        if atual == fim:
            break

        # Reverso para manter a primeira aresta cadastrada como primeira tentativa real.
        for vizinho in reversed(grafo.get(atual, [])):
            if vizinho not in visitados:
                if vizinho not in pais:
                    pais[vizinho] = atual
                pilha.append(vizinho)

    return reconstruir_caminho(pais, inicio, fim), ordem


def bfs(grafo: Grafo, inicio: str, fim: str) -> Tuple[List[str], List[str]]:
    fila = deque([inicio])
    visitados = {inicio}
    ordem = []
    pais: Dict[str, str] = {}

    while fila:
        atual = fila.popleft()
        ordem.append(atual)

        if atual == fim:
            break

        for vizinho in grafo.get(atual, []):
            if vizinho not in visitados:
                visitados.add(vizinho)
                pais[vizinho] = atual
                fila.append(vizinho)

    return reconstruir_caminho(pais, inicio, fim), ordem


def main() -> None:
    grafo, posicoes = construir_grafo_labirinto()
    inicio = "Entrada"
    fim = "Saida"

    caminho_dfs, ordem_dfs = dfs(grafo, inicio, fim)
    caminho_bfs, ordem_bfs = bfs(grafo, inicio, fim)

    print("Questao 3 - Labirinto como grafo")
    print(f"Total de vertices: {len(grafo)}")
    print(f"Total de arestas: {sum(len(v) for v in grafo.values()) // 2}")

    print("\nPosicoes aproximadas dos vertices:")
    for vertice, pos in posicoes.items():
        print(f"{vertice}: {pos}")

    print("\nCaminho encontrado com DFS:")
    print(" -> ".join(caminho_dfs))
    print(f"Tamanho do caminho DFS: {len(caminho_dfs) - 1} arestas")
    print(f"Vertices visitados pelo DFS: {len(ordem_dfs)}")

    print("\nCaminho encontrado com BFS:")
    print(" -> ".join(caminho_bfs))
    print(f"Tamanho do caminho BFS: {len(caminho_bfs) - 1} arestas")
    print(f"Vertices visitados pelo BFS: {len(ordem_bfs)}")

    print("\nComparacao:")
    print("DFS encontra um caminho valido seguindo uma profundidade por vez.")
    print("BFS encontra o menor caminho em numero de arestas porque expande por niveis.")


if __name__ == "__main__":
    main()
