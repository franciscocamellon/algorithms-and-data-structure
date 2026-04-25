"""
Exercicio 8 - Regua recursiva de ordem n.

Uma regua de ordem n tem marcas no intervalo [0, 2^n]. O traco do
meio tem comprimento n, os tracos do meio das duas metades tem n-1,
e assim por diante ate os tracos de comprimento 1 nos inteiros.

A recursao segue a ideia "dividir para conquistar":
    regua(esq, dir, altura)
        desenha metade esquerda com altura - 1
        desenha marca central com altura
        desenha metade direita com altura - 1
"""


def desenhar_regua(n: int) -> None:
    """Imprime uma regua de ordem n."""
    _regua(0, 2 ** n, n)


def _regua(esq: int, dir: int, altura: int) -> None:
    # Caso base: altura zero nao produz marca.
    if altura < 1:
        return

    meio = (esq + dir) // 2

    _regua(esq, meio, altura - 1)        # metade esquerda
    print(" " * meio + "-" * altura)      # marca central
    _regua(meio, dir, altura - 1)        # metade direita


def desenhar_regua_horizontal(n: int) -> None:
    """Mesma ideia, mas impressa em formato de "regua de verdade",
    horizontalmente (com os tracos apontando para baixo).
    """
    largura = 2 ** n
    # Matriz de caracteres: cada coluna e uma posicao da regua.
    # linha 0 = base (linha principal), linhas abaixo = tracos.
    tracos = [0] * (largura + 1)
    _marcar(0, largura, n, tracos)

    altura_max = max(tracos)
    # Linha base com inteiros abaixo.
    print("-" * (largura + 1))
    for h in range(altura_max, 0, -1):
        linha = "".join("|" if tracos[i] >= h else " "
                        for i in range(largura + 1))
        print(linha)


def _marcar(esq: int, dir: int, altura: int, tracos: list) -> None:
    if altura < 1:
        return
    meio = (esq + dir) // 2
    tracos[meio] = max(tracos[meio], altura)
    _marcar(esq, meio, altura - 1, tracos)
    _marcar(meio, dir, altura - 1, tracos)


if __name__ == "__main__":
    print(">>> Regua de ordem 4 (formato vertical):")
    desenhar_regua(4)

    print("\n>>> Regua de ordem 4 (formato horizontal):")
    desenhar_regua_horizontal(4)
