import time
import random
from pathlib import Path

from sorting.bubble_sort import BubbleSort
from sorting.insertion_sort import InsertionSort
from sorting.selection_sort import SelectionSort
from utils.constants import SORT_INPUT_FILE, SORT_SAMPLE_SIZE
from utils.util import measure_time, run_metrics, read_files




def print_header():

    print("\n" + "=" * 80)
    print("SORTING BENCHMARK")
    print("=" * 80)


def benchmark_case(name, data):

    print(f"\nSCENARIO: {name}")
    print("-" * 80)

    algorithms = [

        ("Bubble", BubbleSort.bubble_sort),
        ("Bubble Optimized", BubbleSort.bubble_sort_optimized),

        ("Insertion", InsertionSort.insertion_sort),
        ("Insertion Optimized", InsertionSort.insertion_sort_optimized),

        ("Selection", SelectionSort.selection_sort),
        ("Selection Optimized", SelectionSort.selection_sort_optimized),
    ]

    metrics_algorithms = [

        ("Bubble Metrics", BubbleSort.bubble_sort_with_metrics),
        ("Insertion Metrics", InsertionSort.insertion_sort_with_metrics),
        ("Selection Metrics", SelectionSort.selection_sort_with_metrics),
    ]

    for size in SORT_SAMPLE_SIZE:

        subset = data[:size]

        print(f"\nDATA SIZE: {size}")
        print("-" * 40)

        for name_alg, func in algorithms:
            test_data = subset.copy()
            elapsed = measure_time(func, test_data)

            print(f"{name_alg:<22} time: {elapsed:.6f}s")

        print("\n--- METRICS ---")

        for name_alg, func in metrics_algorithms:
            test_data = subset.copy()
            elapsed, comparisons, swaps = run_metrics(func, test_data)

            print(
                f"{name_alg:<22} time: {elapsed:.6f}s "
                f"comparisons: {comparisons} swaps: {swaps}"
            )


def main():

    if not Path(SORT_INPUT_FILE).exists():
        print("Input file not found.")
        return

    data = read_files(SORT_INPUT_FILE)

    print_header()

    # original order
    benchmark_case("ORIGINAL DATA", data)

    # sorted
    sorted_data = sorted(data)
    benchmark_case("SORTED DATA", sorted_data)

    # shuffled
    shuffled_data = data.copy()
    random.shuffle(shuffled_data)
    benchmark_case("SHUFFLED DATA", shuffled_data)


if __name__ == "__main__":
    main()
