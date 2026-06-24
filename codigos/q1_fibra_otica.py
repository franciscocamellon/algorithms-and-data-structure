# Questao 1 - Rede de fibra otica
# Algoritmos implementados manualmente: Kruskal para arvore geradora minima
# e Dijkstra para menor latencia a partir da cidade 0.

NUM_CITIES = 30
CONNECTIONS = [
    (0, 1, 45, 3), (0, 2, 60, 8), (0, 3, 75, 12), (1, 2, 20, 2), (1, 4, 55, 6),
    (2, 3, 35, 4), (2, 5, 40, 5), (3, 6, 80, 10), (4, 5, 15, 1), (4, 7, 90, 14),
    (5, 6, 30, 3), (5, 8, 50, 7), (6, 9, 65, 9), (7, 8, 25, 2), (7, 10, 70, 11),
    (8, 9, 45, 5), (8, 11, 60, 8), (9, 12, 85, 13), (10, 11, 15, 1), (10, 13, 50, 6),
    (11, 12, 40, 4), (11, 14, 55, 7), (12, 15, 75, 10), (13, 14, 30, 3), (13, 16, 65, 9),
    (14, 15, 35, 4), (14, 17, 45, 6), (15, 18, 90, 15), (16, 17, 20, 2), (16, 19, 55, 8),
    (17, 18, 40, 5), (17, 20, 60, 9), (18, 21, 80, 12), (19, 20, 25, 3), (19, 22, 70, 11),
    (20, 21, 35, 4), (20, 23, 50, 7), (21, 24, 75, 10), (22, 23, 15, 1), (22, 25, 60, 8),
    (23, 24, 45, 6), (23, 26, 55, 7), (24, 27, 90, 14), (25, 26, 30, 3), (25, 28, 65, 9),
    (26, 27, 40, 5), (26, 29, 70, 11), (27, 29, 50, 6), (28, 29, 25, 2), (0, 4, 110, 18),
    (1, 5, 85, 11), (2, 6, 95, 14), (3, 9, 120, 22), (4, 8, 70, 9), (5, 9, 60, 8),
    (6, 12, 110, 16), (7, 11, 65, 9), (8, 12, 80, 11), (9, 15, 130, 24), (10, 14, 55, 7),
    (11, 15, 70, 9), (12, 18, 115, 19), (13, 17, 60, 8), (14, 18, 75, 10), (15, 21, 140, 25),
    (16, 20, 65, 9), (17, 21, 85, 12), (18, 24, 125, 20), (19, 23, 60, 8), (20, 24, 80, 11),
    (21, 27, 135, 23), (22, 26, 55, 7), (23, 27, 75, 10), (24, 29, 110, 17), (0, 7, 200, 35),
    (3, 12, 180, 28), (10, 19, 150, 22), (13, 22, 140, 21), (16, 25, 160, 26), (1, 8, 95, 13),
    (2, 9, 105, 15), (7, 13, 85, 12), (11, 17, 90, 13), (19, 25, 80, 12), (20, 26, 85, 13)
]


def merge_sort_by_cost(edges):
    if len(edges) <= 1:
        return edges[:]
    middle = len(edges) // 2
    left = merge_sort_by_cost(edges[:middle])
    right = merge_sort_by_cost(edges[middle:])
    return merge_edges(left, right)


def merge_edges(left, right):
    result = []
    i = 0
    j = 0
    while i < len(left) and j < len(right):
        if left[i][2] <= right[j][2]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1
    while i < len(left):
        result.append(left[i])
        i += 1
    while j < len(right):
        result.append(right[j])
        j += 1
    return result


class DisjointSet:
    def __init__(self, size):
        self.parent = [i for i in range(size)]
        self.rank = [0 for _ in range(size)]

    def find(self, item):
        if self.parent[item] != item:
            self.parent[item] = self.find(self.parent[item])
        return self.parent[item]

    def union(self, a, b):
        root_a = self.find(a)
        root_b = self.find(b)
        if root_a == root_b:
            return False
        if self.rank[root_a] < self.rank[root_b]:
            self.parent[root_a] = root_b
        elif self.rank[root_a] > self.rank[root_b]:
            self.parent[root_b] = root_a
        else:
            self.parent[root_b] = root_a
            self.rank[root_a] += 1
        return True


def kruskal_mst(num_cities, connections):
    sorted_edges = merge_sort_by_cost(connections)
    ds = DisjointSet(num_cities)
    chosen_edges = []
    total_cost = 0

    for origin, destination, cost, latency in sorted_edges:
        if ds.union(origin, destination):
            chosen_edges.append((origin, destination, cost, latency))
            total_cost += cost
            if len(chosen_edges) == num_cities - 1:
                break
    return chosen_edges, total_cost


class MinHeap:
    def __init__(self):
        self.data = []

    def is_empty(self):
        return len(self.data) == 0

    def push(self, item):
        self.data.append(item)
        self._bubble_up(len(self.data) - 1)

    def pop(self):
        if self.is_empty():
            return None
        root = self.data[0]
        last = self.data.pop()
        if not self.is_empty():
            self.data[0] = last
            self._bubble_down(0)
        return root

    def _bubble_up(self, index):
        while index > 0:
            parent = (index - 1) // 2
            if self.data[index][0] < self.data[parent][0]:
                self.data[index], self.data[parent] = self.data[parent], self.data[index]
                index = parent
            else:
                break

    def _bubble_down(self, index):
        size = len(self.data)
        while True:
            left = 2 * index + 1
            right = 2 * index + 2
            smallest = index

            if left < size and self.data[left][0] < self.data[smallest][0]:
                smallest = left
            if right < size and self.data[right][0] < self.data[smallest][0]:
                smallest = right

            if smallest == index:
                break
            self.data[index], self.data[smallest] = self.data[smallest], self.data[index]
            index = smallest


def build_latency_graph(num_cities, connections):
    graph = [[] for _ in range(num_cities)]
    for origin, destination, cost, latency in connections:
        graph[origin].append((destination, latency))
        graph[destination].append((origin, latency))
    return graph


def dijkstra_latency(num_cities, connections, start):
    graph = build_latency_graph(num_cities, connections)
    infinity = 10**9
    distances = [infinity for _ in range(num_cities)]
    visited = [False for _ in range(num_cities)]
    distances[start] = 0

    heap = MinHeap()
    heap.push((0, start))

    while not heap.is_empty():
        current_distance, current_city = heap.pop()
        if visited[current_city]:
            continue
        visited[current_city] = True

        for neighbor, latency in graph[current_city]:
            new_distance = current_distance + latency
            if new_distance < distances[neighbor]:
                distances[neighbor] = new_distance
                heap.push((new_distance, neighbor))

    return distances


def main():
    mst_edges, total_cost = kruskal_mst(NUM_CITIES, CONNECTIONS)
    latencies = dijkstra_latency(NUM_CITIES, CONNECTIONS, 0)

    print("=== QUESTAO 1 - REDE DE FIBRA OTICA ===")
    print("\n[Etapa de Infraestrutura - Kruskal]")
    for edge in mst_edges:
        origin, destination, cost, latency = edge
        print(f"Cidade {origin:02d} <-> Cidade {destination:02d} | custo={cost:3d} | latencia={latency:2d} ms")
    print(f"Custo total da rede minima: {total_cost}")
    print(f"Total de conexoes escolhidas: {len(mst_edges)}")

    print("\n[Etapa de Operacao - Dijkstra na rede completa]")
    worst_city = 0
    worst_latency = 0
    for city, latency in enumerate(latencies):
        print(f"Cidade 0 -> Cidade {city:02d}: {latency:2d} ms")
        if latency > worst_latency:
            worst_latency = latency
            worst_city = city
    print(f"\nPior latencia acumulada: Cidade {worst_city} com {worst_latency} ms")


if __name__ == "__main__":
    main()
