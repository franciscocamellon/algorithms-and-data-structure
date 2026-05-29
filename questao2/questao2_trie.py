"""
Questão 2 - Trie para palavras da língua portuguesa.

Métodos implementados:
- inserir
- buscar
- remover
- listar
- autocompletar
- autocorrigir
"""

from dataclasses import dataclass, field
from typing import Dict, List, Optional, Tuple


@dataclass
class TrieNode:
    filhos: Dict[str, "TrieNode"] = field(default_factory=dict)
    fim_palavra: bool = False


class Trie:
    def __init__(self) -> None:
        self.raiz = TrieNode()
        self.total = 0

    @staticmethod
    def _normalizar(palavra: str) -> str:
        return palavra.strip().lower()

    def inserir(self, palavra: str) -> None:
        palavra = self._normalizar(palavra)
        if not palavra:
            return

        atual = self.raiz
        for letra in palavra:
            if letra not in atual.filhos:
                atual.filhos[letra] = TrieNode()
            atual = atual.filhos[letra]

        if not atual.fim_palavra:
            atual.fim_palavra = True
            self.total += 1

    def buscar(self, palavra: str) -> bool:
        no = self._buscar_no(self._normalizar(palavra))
        return no is not None and no.fim_palavra

    def remover(self, palavra: str) -> bool:
        palavra = self._normalizar(palavra)
        if not palavra or not self.buscar(palavra):
            return False

        def remover_rec(no: TrieNode, indice: int) -> bool:
            if indice == len(palavra):
                no.fim_palavra = False
                return len(no.filhos) == 0

            letra = palavra[indice]
            filho = no.filhos[letra]
            deve_apagar_filho = remover_rec(filho, indice + 1)

            if deve_apagar_filho:
                del no.filhos[letra]

            return not no.fim_palavra and len(no.filhos) == 0

        remover_rec(self.raiz, 0)
        self.total -= 1
        return True

    def listar(self) -> List[str]:
        palavras: List[str] = []
        self._coletar(self.raiz, "", palavras)
        return palavras

    def autocompletar(self, prefixo: str, limite: int = 10) -> List[str]:
        prefixo = self._normalizar(prefixo)
        no = self._buscar_no(prefixo)
        if no is None:
            return []

        palavras: List[str] = []
        self._coletar(no, prefixo, palavras)
        return palavras[:limite]

    def autocorrigir(self, palavra: str, limite: int = 5, distancia_maxima: int = 2) -> List[Tuple[str, int]]:
        palavra = self._normalizar(palavra)
        candidatos: List[Tuple[str, int]] = []
        for termo in self.listar():
            distancia = distancia_levenshtein(palavra, termo)
            if distancia <= distancia_maxima:
                candidatos.append((termo, distancia))

        candidatos.sort(key=lambda item: (item[1], item[0]))
        return candidatos[:limite]

    def _buscar_no(self, texto: str) -> Optional[TrieNode]:
        atual = self.raiz
        for letra in texto:
            if letra not in atual.filhos:
                return None
            atual = atual.filhos[letra]
        return atual

    def _coletar(self, no: TrieNode, prefixo: str, palavras: List[str]) -> None:
        if no.fim_palavra:
            palavras.append(prefixo)
        for letra in sorted(no.filhos.keys()):
            self._coletar(no.filhos[letra], prefixo + letra, palavras)


def distancia_levenshtein(a: str, b: str) -> int:
    if a == b:
        return 0
    if len(a) < len(b):
        a, b = b, a

    anterior = list(range(len(b) + 1))
    for i, ca in enumerate(a, start=1):
        atual = [i]
        for j, cb in enumerate(b, start=1):
            insercao = atual[j - 1] + 1
            remocao = anterior[j] + 1
            substituicao = anterior[j - 1] + (0 if ca == cb else 1)
            atual.append(min(insercao, remocao, substituicao))
        anterior = atual
    return anterior[-1]


PALAVRAS_PORTUGUES = [
    "a", "o", "e", "de", "do", "da", "em", "um", "uma", "para",
    "com", "nao", "por", "mais", "como", "mas", "foi", "ao", "ele", "das",
    "tem", "seu", "sua", "ou", "ser", "quando", "muito", "ha", "nos", "ja",
    "esta", "eu", "tambem", "so", "pelo", "pela", "ate", "isso", "ela", "entre",
    "era", "depois", "sem", "mesmo", "aos", "ter", "seus", "quem", "nas", "me",
    "esse", "eles", "estao", "voce", "tinha", "foram", "essa", "num", "nem", "suas",
    "meu", "minha", "temos", "numa", "pelos", "elas", "havia", "seja", "qual", "sera",
    "nosso", "tenho", "lhe", "deles", "essas", "esses", "pelas", "este", "fosse", "dele",
    "tu", "te", "voces", "vos", "lhes", "meus", "minhas", "teu", "tua", "teus",
    "tuas", "nosso", "nossa", "nossos", "nossas", "dela", "delas", "esta", "estes", "estas",
    "aquele", "aquela", "aqueles", "aquelas", "isto", "aquilo", "casa", "tempo", "dia", "ano",
    "pessoa", "gente", "vida", "trabalho", "mundo", "pais", "forma", "parte", "problema", "lugar",
    "programa", "processo", "professor", "projeto", "algoritmo", "arvore", "computador", "dado", "teste", "palavra",
]


def carregar_trie_padrao() -> Trie:
    trie = Trie()
    for palavra in PALAVRAS_PORTUGUES:
        trie.inserir(palavra)
    return trie


def main() -> None:
    trie = carregar_trie_padrao()

    print("Questao 2 - Trie de palavras em portugues")
    print(f"Total inicial de palavras: {trie.total}")

    testes_busca = ["casa", "programa", "banana", "processo"]
    print("\nBuscas:")
    for palavra in testes_busca:
        print(f"buscar('{palavra}') -> {trie.buscar(palavra)}")

    print("\nInsercao:")
    trie.inserir("estrutura")
    print(f"buscar('estrutura') -> {trie.buscar('estrutura')}")

    print("\nAutocompletar prefixo 'pro':")
    print(trie.autocompletar("pro", limite=10))

    print("\nAutocorrecao de 'pesssoa':")
    print(trie.autocorrigir("pesssoa", limite=5, distancia_maxima=2))

    print("\nRemocao:")
    print(f"remover('casa') -> {trie.remover('casa')}")
    print(f"buscar('casa') -> {trie.buscar('casa')}")
    print(f"Total final de palavras: {trie.total}")

    print("\nPrimeiras 30 palavras listadas em ordem alfabetica:")
    print(trie.listar()[:30])


if __name__ == "__main__":
    main()
