# Questao 2 - Bin Packing com heuristicas gulosas
# Implementa Next-Fit e First-Fit Decreasing sem usar algoritmos prontos de empacotamento.

SERVER_CAPACITY = 100
REQUESTED_VMS = [
    48, 12, 35, 22, 17, 65, 8, 42, 53, 29,
    14, 38, 47, 19, 25, 61, 33, 9, 55, 23,
    44, 16, 50, 31, 11, 28, 58, 41, 13, 37,
    62, 21, 45, 18, 26, 52, 34, 7, 49, 20,
    39, 15, 57, 32, 12, 27, 54, 43, 10, 36,
    60, 24, 46, 16, 22, 51, 30, 8, 40, 25
]


def selection_sort_desc(values):
    ordered = values[:]
    size = len(ordered)
    for i in range(size - 1):
        max_index = i
        for j in range(i + 1, size):
            if ordered[j] > ordered[max_index]:
                max_index = j
        if max_index != i:
            ordered[i], ordered[max_index] = ordered[max_index], ordered[i]
    return ordered


def next_fit(vms, capacity):
    servers = []
    current_server = []
    current_total = 0

    for vm in vms:
        if current_total + vm <= capacity:
            current_server.append(vm)
            current_total += vm
        else:
            servers.append(current_server)
            current_server = [vm]
            current_total = vm

    if current_server:
        servers.append(current_server)
    return servers


def first_fit_decreasing(vms, capacity):
    ordered_vms = selection_sort_desc(vms)
    servers = []

    for vm in ordered_vms:
        placed = False
        for server in servers:
            if sum(server) + vm <= capacity:
                server.append(vm)
                placed = True
                break
        if not placed:
            servers.append([vm])
    return servers


def print_report(name, servers):
    print(f"\n[{name}]")
    print(f"- Servidores utilizados: {len(servers)}")
    total_used = 0
    for i, server in enumerate(servers, start=1):
        used = sum(server)
        total_used += used
        free = SERVER_CAPACITY - used
        print(f"Servidor {i:02d}: {server} | Total: {used:3d}/100 GB | Livre: {free:2d} GB")
    total_capacity = len(servers) * SERVER_CAPACITY
    usage = total_used / total_capacity * 100
    print(f"Uso total de RAM: {total_used}/{total_capacity} GB ({usage:.2f}%)")


def main():
    total_ram = sum(REQUESTED_VMS)
    lower_bound = total_ram // SERVER_CAPACITY
    if total_ram % SERVER_CAPACITY != 0:
        lower_bound += 1

    nf_servers = next_fit(REQUESTED_VMS, SERVER_CAPACITY)
    ffd_servers = first_fit_decreasing(REQUESTED_VMS, SERVER_CAPACITY)

    print("=== RESULTADO DA ALOCACAO (HEURISTICAS) ===")
    print(f"Total de VMs: {len(REQUESTED_VMS)}")
    print(f"RAM total solicitada: {total_ram} GB")
    print(f"Limite inferior teorico: {lower_bound} servidores")

    print_report("Heuristica Next-Fit", nf_servers)
    print_report("Heuristica First-Fit Decreasing", ffd_servers)

    saved = len(nf_servers) - len(ffd_servers)
    print("\n[Conclusao]")
    print(f"A heuristica First-Fit Decreasing economizou {saved} servidores em relacao a Next-Fit.")


if __name__ == "__main__":
    main()
