from pathlib import Path

from structures.hashtable_structure import HashtableStructure
from structures.queue_structure import QueueStructure
from structures.stack_structure import StackStructure
from utils.constants import STRUCTURES_LOOP_REPETITIONS, STRUCTURES_INPUT_FILE
from utils.util import measure, kb, measure_loop, read_files


STRUCTURES = [
        ("Hashtable", HashtableStructure),
        ("Stack", StackStructure),
        ("Queue", QueueStructure),
    ]


def benchmark_simple_access(items):
    print("\n" + "=" * 90)
    print("ETAPA 1A — RECUPERAÇÃO SIMPLES DAS POSIÇÕES EXIGIDAS")
    print("=" * 90)
    print("Observação: esta etapa valida funcionalmente a recuperação dos itens.")
    print("Os tempos unitários são muito pequenos e servem apenas como referência inicial.")

    positions = [1, 100, 1000, 5000, len(items)]

    for name, struct in STRUCTURES:
        instance = struct.build(items)

        print(f"\n{name}")
        print("-" * 90)

        for position in positions:
            value, measured_time, peak_memory = measure(struct.get_item, instance, position)
            print(
                f"pos {position:<8} | time {measured_time:>10.6f}s | mem {kb(peak_memory):>8.2f} KB | {value}"
            )


def benchmark_loop_access(items):
    print("\n" + "=" * 90)
    print("ETAPA 1B — RECUPERAÇÃO EM LOOP PARA MÉDIA DE TEMPO")
    print("=" * 90)
    print(f"Repetições por posição: {STRUCTURES_LOOP_REPETITIONS}")
    print("Observação: esta etapa amplifica a medição para tornar as comparações mais confiáveis.")

    positions = [1, 100, 1000, 5000, len(items)]

    for name, struct in STRUCTURES:
        instance = struct.build(items)

        print(f"\n{name}")
        print("-" * 90)
        print("Position   Total Time(s)   Avg Time(s)      Memory(KB)")
        print("-" * 90)

        for position in positions:
            value, total_time, average_time, peak_memory = measure_loop(
                struct.get_item,
                instance,
                position,
                STRUCTURES_LOOP_REPETITIONS
            )

            print(
                f"{position:<10} {total_time:>13.6f}   {average_time:>12.10f}   {kb(peak_memory):>10.2f}"
            )

        print()


def benchmark(items):
    print("\n" + "=" * 90)
    print("ETAPA 2 — BENCHMARK GERAL DAS ESTRUTURAS")
    print("=" * 90)

    sizes = [10000, 100000, len(items)]

    for size in sizes:
        subset = items[:size]

        print(f"\nSIZE: {size}")
        print("Structure   Operation   Time(s)     Memory(KB)")
        print("-" * 50)

        for name, struct in STRUCTURES:
            instance, measured_time, peak_memory = measure(struct.build, subset)
            print(f"{name:<11} Build       {measured_time:>8.6f}   {kb(peak_memory):>10.2f}")

            _, measured_time, peak_memory = measure(struct.get_item, instance, len(subset))
            print(f"{name:<11} Access      {measured_time:>8.6f}   {kb(peak_memory):>10.2f}")

            _, measured_time, peak_memory = measure(struct.add_item, instance, "test_file")
            print(f"{name:<11} Add         {measured_time:>8.6f}   {kb(peak_memory):>10.2f}")

            _, measured_time, peak_memory = measure(struct.remove_item, instance)
            print(f"{name:<11} Remove      {measured_time:>8.6f}   {kb(peak_memory):>10.2f}")

        print()


def main():
    if not Path(STRUCTURES_INPUT_FILE).exists():
        print("Arquivo não encontrado.")
        return

    items = read_files(STRUCTURES_INPUT_FILE)

    if not items:
        print("Nenhum item encontrado.")
        return

    print("=" * 90)
    print("BENCHMARK DE ESTRUTURAS DE DADOS")
    print("=" * 90)
    print(f"Total de arquivos carregados: {len(items)}")

    benchmark_simple_access(items)
    benchmark_loop_access(items)
    benchmark(items)


if __name__ == "__main__":
    main()
