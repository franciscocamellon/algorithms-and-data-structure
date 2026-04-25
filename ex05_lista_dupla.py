from __future__ import annotations
from typing import Iterable, Iterator, Optional


class No:
    __slots__ = ("texto", "ant", "prox")

    def __init__(self, texto: str) -> None:
        self.texto: str = texto
        self.ant: Optional[No] = None
        self.prox: Optional[No] = None


class TextoDuplamenteEncadeado:

    def __init__(self, linhas: Iterable[str] = ()) -> None:
        self.cabeca: Optional[No] = None
        self.cauda: Optional[No] = None
        self._tamanho: int = 0
        for linha in linhas:
            self.append(linha)


    def __len__(self) -> int:
        return self._tamanho

    def __iter__(self) -> Iterator[str]:
        no = self.cabeca
        while no is not None:
            yield no.texto
            no = no.prox

    def no_na_posicao(self, pos: int) -> No:
        if not 1 <= pos <= self._tamanho:
            raise IndexError(f"posição {pos} fora do intervalo")

        if pos <= self._tamanho // 2:
            no = self.cabeca
            for _ in range(pos - 1):
                no = no.prox
        else:
            no = self.cauda
            for _ in range(self._tamanho - pos):
                no = no.ant
        return no


    def append(self, texto: str) -> None:
        novo = No(texto)
        if self.cauda is None:
            self.cabeca = self.cauda = novo
        else:
            novo.ant = self.cauda
            self.cauda.prox = novo
            self.cauda = novo
        self._tamanho += 1

    def inserir_apos(self, pos: int, texto: str) -> None:
        novo = No(texto)
        if pos == 0:
            novo.prox = self.cabeca
            if self.cabeca is not None:
                self.cabeca.ant = novo
            self.cabeca = novo
            if self.cauda is None:
                self.cauda = novo
        else:
            ref = self.no_na_posicao(pos)
            novo.ant = ref
            novo.prox = ref.prox
            if ref.prox is not None:
                ref.prox.ant = novo
            else:
                self.cauda = novo
            ref.prox = novo
        self._tamanho += 1


    def remover(self, pos: int) -> str:
        no = self.no_na_posicao(pos)
        if no.ant is not None:
            no.ant.prox = no.prox
        else:
            self.cabeca = no.prox
        if no.prox is not None:
            no.prox.ant = no.ant
        else:
            self.cauda = no.ant
        self._tamanho -= 1
        return no.texto


    def mostrar(self) -> None:
        for i, linha in enumerate(self, start=1):
            print(f"{i:>3}: {linha}")


if __name__ == "__main__":
    texto_inicial = [
        "A natureza,",
        "dizem-nos,",
        "e apenas o habito...",
        "",
        "(Rousseau)",
    ]
    t = TextoDuplamenteEncadeado(texto_inicial)
    print(">>> Texto original:")
    t.mostrar()

    print("\n>>> Inserindo nova linha apos a linha 2:")
    t.inserir_apos(2, "segundo eles mesmos,")
    t.mostrar()

    print("\n>>> Removendo a linha 4:")
    t.remover(4)
    t.mostrar()

    print("\n>>> Percorrendo de tras para frente:")
    no = t.cauda
    while no is not None:
        print(no.texto)
        no = no.ant
