import ipaddress


class Node:
    def __init__(self):
        self.children = {0: None, 1: None}
        self.is_terminal = False
        self.route_id = None
        # usado na compressão de caminho: sequência de bits pulados neste nó
        self.skip_bits = []


class TrieLPM:
    def __init__(self):
        # IPv4 usa 32 bits e IPv6 usa 128 bits, por isso mantive uma raiz para cada versão.
        self.roots = {4: Node(), 6: Node()}

    def _get_bit(self, ip_int, pos, max_bits):
        """Extrai o bit na posição pos, da esquerda para a direita."""
        return (ip_int >> (max_bits - 1 - pos)) & 1

    def insert(self, cidr, route_id):
        network = ipaddress.ip_network(cidr, strict=False)
        ip_int = int(network.network_address)
        max_bits = network.max_prefixlen
        prefix_len = network.prefixlen
        curr = self.roots[network.version]

        for i in range(prefix_len):
            bit = self._get_bit(ip_int, i, max_bits)
            if curr.children[bit] is None:
                curr.children[bit] = Node()
            curr = curr.children[bit]

        curr.is_terminal = True
        curr.route_id = route_id

    def lookup(self, ip_str):
        ip_obj = ipaddress.ip_address(ip_str)
        ip_int = int(ip_obj)
        max_bits = ip_obj.max_prefixlen
        curr = self.roots[ip_obj.version]
        last_route_id = curr.route_id if curr.is_terminal else None
        pos = 0

        while curr is not None:
            # Se o nó possui bits comprimidos, compara todos de uma vez.
            for expected_bit in curr.skip_bits:
                if pos >= max_bits:
                    return last_route_id
                if self._get_bit(ip_int, pos, max_bits) != expected_bit:
                    return last_route_id
                pos += 1

            if curr.is_terminal:
                last_route_id = curr.route_id

            if pos >= max_bits:
                return last_route_id

            bit = self._get_bit(ip_int, pos, max_bits)
            curr = curr.children[bit]
            pos += 1

        return last_route_id

    def compress_paths(self):
        """Aplica uma compressão simples em nós que só têm um filho e não são terminais."""
        for version in self.roots:
            self._compress_node(self.roots[version])

    def _compress_node(self, node):
        if node is None:
            return None

        for bit in [0, 1]:
            if node.children[bit] is not None:
                node.children[bit] = self._compress_node(node.children[bit])

        while not node.is_terminal:
            filhos_existentes = [(b, f) for b, f in node.children.items() if f is not None]
            if len(filhos_existentes) != 1:
                break

            bit, child = filhos_existentes[0]
            node.skip_bits.append(bit)
            node.skip_bits.extend(child.skip_bits)
            node.children = child.children
            node.is_terminal = child.is_terminal
            node.route_id = child.route_id

        return node


if __name__ == "__main__":
    trie = TrieLPM()

    # Tabela de roteamento do enunciado
    trie.insert("192.168.0.0/16", 10)
    trie.insert("192.168.1.0/24", 20)
    trie.insert("192.168.1.128/25", 30)
    trie.insert("10.0.0.0/8", 40)
    trie.insert("0.0.0.0/0", 50)
    trie.insert("2001:db8::/32", 100)
    trie.insert("2001:db8:ab::/48", 200)

    # Compressão opcional para reduzir caminhos longos, principalmente no IPv6.
    trie.compress_paths()

    testes = [
        ("192.168.0.50", 10),
        ("192.168.1.20", 20),
        ("192.168.1.150", 30),
        ("10.255.0.1", 40),
        ("8.8.8.8", 50),
        ("2001:db8:cafe::1", 100),
        ("2001:db8:ab::1", 200),
    ]

    for ip, esperado in testes:
        obtido = trie.lookup(ip)
        status = "OK" if obtido == esperado else "ERRO"
        print(f"{ip:22} -> rota {obtido:3} | esperado {esperado:3} | {status}")
