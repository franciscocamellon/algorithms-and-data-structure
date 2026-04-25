"""
Exercicio 6 - Editor de textos baseado em lista duplamente encadeada.

Comandos:
    I <n>             Insere linhas apos a linha <n> (ou apos a corrente).
                      Digite '.' sozinho para sair do modo insercao.
    E <i>,<f>         Exclui linhas de <i> ate <f>. Sem parametros: corrente.
    D <i>,<f>,<p>     Duplica o bloco <i>..<f> apos a linha <p>.
    L <i>,<f>         Lista linhas de <i> ate <f>. Sem parametros: tudo.
    C <arq>,<n>       Carrega <arq> apos a linha <n> (ou apos a corrente).
    S <arq>,<i>,<f>   Salva <i>..<f> em <arq>. Sem <i>,<f>: todo o texto.
    A <n>             Altera a linha <n>.
    F                 Finaliza.
"""

from __future__ import annotations
from typing import List, Optional, Tuple

from ex05_lista_dupla import TextoDuplamenteEncadeado


class Editor:
    def __init__(self) -> None:
        self.texto = TextoDuplamenteEncadeado()
        self.corrente: int = 0

    @staticmethod
    def _parse_ints(s: str) -> List[int]:
        return [int(x) for x in s.replace(" ", "").split(",") if x]


    def cmd_inserir(self, n: Optional[int]) -> None:
        pos = n if n is not None else self.corrente
        print(f"[INSERT apos linha {pos}] digite '.' sozinho para sair")
        while True:
            linha = input()
            if linha == ".":
                break
            self.texto.inserir_apos(pos, linha)
            pos += 1
            self.corrente = pos

    def cmd_excluir(self, i: Optional[int], f: Optional[int]) -> None:
        if i is None:
            i = f = self.corrente
        if f is None:
            f = i

        for p in range(f, i - 1, -1):
            self.texto.remover(p)
        self.corrente = max(0, i - 1)

    def cmd_duplicar(self, i: int, f: int, p: int) -> None:

        linhas = [self.texto.no_na_posicao(k).texto for k in range(i, f + 1)]
        pos = p
        for linha in linhas:
            self.texto.inserir_apos(pos, linha)
            pos += 1
        self.corrente = pos

    def cmd_listar(self, i: Optional[int], f: Optional[int]) -> None:
        if i is None:
            i, f = 1, len(self.texto)
        if f is None:
            f = i
        if len(self.texto) == 0:
            print("(texto vazio)")
            return
        for k in range(i, f + 1):
            print(f"{k:>3}: {self.texto.no_na_posicao(k).texto}")

    def cmd_carregar(self, arq: str, n: Optional[int]) -> None:
        pos = n if n is not None else self.corrente
        with open(arq, "r", encoding="utf-8") as fh:
            for linha in fh.read().splitlines():
                self.texto.inserir_apos(pos, linha)
                pos += 1
        self.corrente = pos

    def cmd_salvar(self, arq: str, i: Optional[int], f: Optional[int]) -> None:
        if i is None:
            i, f = 1, len(self.texto)
        if f is None:
            f = i
        with open(arq, "w", encoding="utf-8") as fh:
            for k in range(i, f + 1):
                fh.write(self.texto.no_na_posicao(k).texto + "\n")
        print(f"Salvas {f - i + 1} linha(s) em {arq}")

    def cmd_alterar(self, n: int) -> None:
        atual = self.texto.no_na_posicao(n)
        print(f"Linha atual: {atual.texto}")
        atual.texto = input("Nova linha: ")
        self.corrente = n


    def executar(self) -> None:
        print("Editor pronto. Digite F para sair.")
        while True:
            try:
                entrada = input(f"[{self.corrente}]> ").strip()
            except EOFError:
                break
            if not entrada:
                continue

            partes = entrada.split(maxsplit=1)
            op = partes[0].upper()
            args = partes[1] if len(partes) > 1 else ""

            try:
                if op == "F":
                    break
                elif op == "I":
                    n = int(args) if args else None
                    self.cmd_inserir(n)
                elif op == "E":
                    nums = self._parse_ints(args)
                    i = nums[0] if len(nums) >= 1 else None
                    f = nums[1] if len(nums) >= 2 else None
                    self.cmd_excluir(i, f)
                elif op == "D":
                    i, f, p = self._parse_ints(args)
                    self.cmd_duplicar(i, f, p)
                elif op == "L":
                    nums = self._parse_ints(args)
                    i = nums[0] if len(nums) >= 1 else None
                    f = nums[1] if len(nums) >= 2 else None
                    self.cmd_listar(i, f)
                elif op == "C":
                    partes_c = args.split(",")
                    arq = partes_c[0].strip()
                    n = int(partes_c[1]) if len(partes_c) > 1 else None
                    self.cmd_carregar(arq, n)
                elif op == "S":
                    partes_s = args.split(",")
                    arq = partes_s[0].strip()
                    i = int(partes_s[1]) if len(partes_s) > 1 else None
                    f = int(partes_s[2]) if len(partes_s) > 2 else None
                    self.cmd_salvar(arq, i, f)
                elif op == "A":
                    self.cmd_alterar(int(args))
                else:
                    print(f"Comando desconhecido: {op}")
            except Exception as err:
                print(f"Erro: {err}")


if __name__ == "__main__":
    Editor().executar()
