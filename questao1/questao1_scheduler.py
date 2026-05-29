"""
Questão 1 - Simulação de ciclos de processos na CPU.

- Ready queue e waiting queue implementadas com heap mínima manual.
- Prioridade: menor CPU burst tem maior prioridade.
- Escalonamento com quantum para simular alternância de processos.
"""

from dataclasses import dataclass, field
from typing import Callable, Generic, List, Optional, TypeVar
import argparse
import time

T = TypeVar("T")


class MinHeap(Generic[T]):
    """Heap mínima implementada manualmente."""

    def __init__(self, key: Callable[[T], tuple]):
        self._dados: List[T] = []
        self._key = key

    def __len__(self) -> int:
        return len(self._dados)

    def vazia(self) -> bool:
        return len(self._dados) == 0

    def inserir(self, item: T) -> None:
        self._dados.append(item)
        self._subir(len(self._dados) - 1)

    def remover_min(self) -> T:
        if self.vazia():
            raise IndexError("heap vazia")
        if len(self._dados) == 1:
            return self._dados.pop()

        raiz = self._dados[0]
        self._dados[0] = self._dados.pop()
        self._descer(0)
        return raiz

    def consultar_min(self) -> Optional[T]:
        return self._dados[0] if self._dados else None

    def snapshot(self) -> List[T]:
        return sorted(self._dados, key=self._key)

    def _subir(self, i: int) -> None:
        while i > 0:
            pai = (i - 1) // 2
            if self._key(self._dados[i]) >= self._key(self._dados[pai]):
                break
            self._dados[i], self._dados[pai] = self._dados[pai], self._dados[i]
            i = pai

    def _descer(self, i: int) -> None:
        n = len(self._dados)
        while True:
            esquerda = 2 * i + 1
            direita = 2 * i + 2
            menor = i

            if esquerda < n and self._key(self._dados[esquerda]) < self._key(self._dados[menor]):
                menor = esquerda
            if direita < n and self._key(self._dados[direita]) < self._key(self._dados[menor]):
                menor = direita

            if menor == i:
                break

            self._dados[i], self._dados[menor] = self._dados[menor], self._dados[i]
            i = menor


@dataclass
class Processo:
    pid: str
    cpu_burst: int
    restante: int = field(init=False)
    estado: str = field(default="Nova")
    passagens_cpu: int = field(default=0)
    pronto_em: int = field(default=0)

    def __post_init__(self) -> None:
        self.restante = self.cpu_burst

    def resumo(self) -> str:
        return f"{self.pid}(r={self.restante},v={self.passagens_cpu})"


def formatar_lista(processos: List[Processo]) -> str:
    if not processos:
        return "-"
    return ", ".join(p.resumo() for p in processos)


def tabela_markdown(linhas: List[dict]) -> str:
    cabecalho = ["t", "CPU", "uso", "evento", "Pronta", "Suspensa", "Terminada"]
    larguras = {c: len(c) for c in cabecalho}
    for linha in linhas:
        for c in cabecalho:
            larguras[c] = max(larguras[c], len(str(linha[c])))

    def fmt(row):
        return "| " + " | ".join(str(row[c]).ljust(larguras[c]) for c in cabecalho) + " |"

    sep = "| " + " | ".join("-" * larguras[c] for c in cabecalho) + " |"
    return "\n".join([fmt({c: c for c in cabecalho}), sep] + [fmt(l) for l in linhas])


def liberar_processos_suspensos(tempo_atual: int, pronta: MinHeap[Processo], suspensa: MinHeap[Processo]) -> None:
    while not suspensa.vazia() and suspensa.consultar_min().pronto_em <= tempo_atual:
        proc = suspensa.remover_min()
        proc.estado = "Pronta"
        pronta.inserir(proc)


def simular(quantum: int = 3, pausa: float = 0.0) -> List[dict]:
    # Todos os bursts são maiores ou iguais a 9. Com quantum 3, cada processo passa
    # pela CPU pelo menos 3 vezes.
    processos = [
        Processo("P01", 9),
        Processo("P02", 10),
        Processo("P03", 11),
        Processo("P04", 12),
        Processo("P05", 13),
        Processo("P06", 14),
        Processo("P07", 15),
        Processo("P08", 16),
        Processo("P09", 18),
        Processo("P10", 21),
    ]

    pronta = MinHeap[Processo](key=lambda p: (p.cpu_burst, p.pid))
    suspensa = MinHeap[Processo](key=lambda p: (p.pronto_em, p.cpu_burst, p.pid))
    terminados: List[Processo] = []
    linhas: List[dict] = []
    tempo_atual = 0

    # Nova -> Pronta
    for p in processos:
        p.estado = "Pronta"
        pronta.inserir(p)

    while len(terminados) < len(processos):
        liberar_processos_suspensos(tempo_atual, pronta, suspensa)

        if pronta.vazia():
            proximo = suspensa.consultar_min()
            if proximo is None:
                break
            tempo_atual = proximo.pronto_em
            liberar_processos_suspensos(tempo_atual, pronta, suspensa)

        processo = pronta.remover_min()
        processo.estado = "Executando"
        uso_cpu = min(quantum, processo.restante)

        if pausa > 0:
            time.sleep(pausa)

        tempo_atual += uso_cpu
        processo.restante -= uso_cpu
        processo.passagens_cpu += 1

        if processo.restante == 0:
            processo.estado = "Terminada"
            terminados.append(processo)
            evento = f"{processo.pid} terminou"
        elif processo.passagens_cpu % 2 == 0:
            processo.estado = "Suspensa"
            processo.pronto_em = tempo_atual + 2
            suspensa.inserir(processo)
            evento = f"{processo.pid} aguardando I/O ate t={processo.pronto_em}"
        else:
            processo.estado = "Pronta"
            pronta.inserir(processo)
            evento = f"fim do quantum de {processo.pid}"

        linhas.append(
            {
                "t": tempo_atual,
                "CPU": processo.pid,
                "uso": uso_cpu,
                "evento": evento,
                "Pronta": formatar_lista(pronta.snapshot()),
                "Suspensa": formatar_lista(suspensa.snapshot()),
                "Terminada": formatar_lista(terminados),
            }
        )

    return linhas


def main() -> None:
    parser = argparse.ArgumentParser(description="Simulador de ciclos de processos usando heap minima manual.")
    parser.add_argument("--quantum", type=int, default=3)
    parser.add_argument("--sleep", type=float, default=0.0, help="pausa visual por passagem de CPU")
    args = parser.parse_args()

    linhas = simular(quantum=args.quantum, pausa=args.sleep)
    print("Questao 1 - Escalonamento com heap minima manual")
    print(f"Quantum utilizado: {args.quantum}")
    print(tabela_markdown(linhas))

    print("\nResumo de passagens pela CPU:")
    vistos = {}
    for linha in linhas:
        pid = linha["CPU"]
        vistos[pid] = vistos.get(pid, 0) + 1
    for pid in sorted(vistos):
        print(f"{pid}: {vistos[pid]} passagens")


if __name__ == "__main__":
    main()
