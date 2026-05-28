class NoAVL:
    def __init__(self, palavra, significado):
        self.palavra = palavra
        self.significado = significado
        self.esquerda = None
        self.direita = None
        self.altura = 1


class DicionarioAVL:
    def __init__(self):
        self.raiz = None
        self.quantidade = 0

    def _altura(self, no):
        if no is None:
            return 0
        return no.altura

    def _fator_balanceamento(self, no):
        if no is None:
            return 0
        return self._altura(no.esquerda) - self._altura(no.direita)

    def _atualizar_altura(self, no):
        no.altura = 1 + max(
            self._altura(no.esquerda),
            self._altura(no.direita)
        )

    def _rotacao_direita(self, y):
        x = y.esquerda
        t2 = x.direita

        x.direita = y
        y.esquerda = t2

        self._atualizar_altura(y)
        self._atualizar_altura(x)

        return x

    def _rotacao_esquerda(self, x):
        y = x.direita
        t2 = y.esquerda

        y.esquerda = x
        x.direita = t2

        self._atualizar_altura(x)
        self._atualizar_altura(y)

        return y

    def _balancear(self, no):
        fator = self._fator_balanceamento(no)

        # Caso esquerda-esquerda
        if fator > 1 and self._fator_balanceamento(no.esquerda) >= 0:
            return self._rotacao_direita(no)

        # Caso esquerda-direita
        if fator > 1 and self._fator_balanceamento(no.esquerda) < 0:
            no.esquerda = self._rotacao_esquerda(no.esquerda)
            return self._rotacao_direita(no)

        # Caso direita-direita
        if fator < -1 and self._fator_balanceamento(no.direita) <= 0:
            return self._rotacao_esquerda(no)

        # Caso direita-esquerda
        if fator < -1 and self._fator_balanceamento(no.direita) > 0:
            no.direita = self._rotacao_direita(no.direita)
            return self._rotacao_esquerda(no)

        return no

    def inserir(self, palavra, significado):
        palavra = palavra.lower().strip()
        self.raiz = self._inserir(self.raiz, palavra, significado)

    def _inserir(self, no, palavra, significado):
        if no is None:
            self.quantidade += 1
            return NoAVL(palavra, significado)

        if palavra < no.palavra:
            no.esquerda = self._inserir(no.esquerda, palavra, significado)
        elif palavra > no.palavra:
            no.direita = self._inserir(no.direita, palavra, significado)
        else:
            # Se a palavra já existe, apenas atualiza o significado
            no.significado = significado
            return no

        self._atualizar_altura(no)
        return self._balancear(no)

    def buscar(self, palavra):
        palavra = palavra.lower().strip()
        return self._buscar(self.raiz, palavra)

    def _buscar(self, no, palavra):
        if no is None:
            return None

        if palavra == no.palavra:
            return no.significado
        elif palavra < no.palavra:
            return self._buscar(no.esquerda, palavra)
        else:
            return self._buscar(no.direita, palavra)

    def listar_palavras(self):
        palavras = []
        self._em_ordem(self.raiz, palavras)
        return palavras

    def _em_ordem(self, no, palavras):
        if no is not None:
            self._em_ordem(no.esquerda, palavras)
            palavras.append(no.palavra)
            self._em_ordem(no.direita, palavras)

    def remover(self, palavra):
        palavra = palavra.lower().strip()
        self.raiz = self._remover(self.raiz, palavra)

    def _remover(self, no, palavra):
        if no is None:
            return None

        if palavra < no.palavra:
            no.esquerda = self._remover(no.esquerda, palavra)

        elif palavra > no.palavra:
            no.direita = self._remover(no.direita, palavra)

        else:
            # Caso 1: nó sem filho
            if no.esquerda is None and no.direita is None:
                self.quantidade -= 1
                return None

            # Caso 2: nó com apenas um filho
            elif no.esquerda is None:
                self.quantidade -= 1
                return no.direita

            elif no.direita is None:
                self.quantidade -= 1
                return no.esquerda

            # Caso 3: nó com dois filhos
            sucessor = self._menor_valor(no.direita)
            no.palavra = sucessor.palavra
            no.significado = sucessor.significado
            no.direita = self._remover(no.direita, sucessor.palavra)

        self._atualizar_altura(no)
        return self._balancear(no)

    def _menor_valor(self, no):
        atual = no
        while atual.esquerda is not None:
            atual = atual.esquerda
        return atual

    def informar_altura(self):
        return self._altura(self.raiz)

    def informar_quantidade(self):
        return self.quantidade


if __name__ == "__main__":
    dicionario = DicionarioAVL()

    dicionario.inserir("algoritmo", "Sequência de passos para resolver um problema.")
    dicionario.inserir("árvore", "Estrutura de dados hierárquica.")
    dicionario.inserir("pilha", "Estrutura do tipo LIFO.")
    dicionario.inserir("fila", "Estrutura do tipo FIFO.")
    dicionario.inserir("grafo", "Estrutura formada por vértices e arestas.")

    print("Busca por 'árvore':")
    print(dicionario.buscar("árvore"))

    print("\nPalavras no dicionário:")
    print(dicionario.listar_palavras())

    print("\nAltura da árvore:")
    print(dicionario.informar_altura())

    print("\nQuantidade de itens:")
    print(dicionario.informar_quantidade())

    print("\nRemovendo 'pilha'...")
    dicionario.remover("pilha")

    print("\nPalavras após remoção:")
    print(dicionario.listar_palavras())

    print("\nQuantidade de itens após remoção:")
    print(dicionario.informar_quantidade())