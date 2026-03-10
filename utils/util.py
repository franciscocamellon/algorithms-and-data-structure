import time
import tracemalloc
from pathlib import Path


def read_files(path):
    with open(path, "r", encoding="utf-8") as f:
        return [line.strip() for line in f if line.strip()]


def measure(function, *args):
    tracemalloc.start()

    start = time.perf_counter()
    result = function(*args)
    end = time.perf_counter()

    _, peak = tracemalloc.get_traced_memory()
    tracemalloc.stop()

    return result, end - start, peak


def measure_time(sort_function, data):

    start = time.perf_counter()
    sort_function(data)
    end = time.perf_counter()

    return end - start


def measure_loop(function, structure, position, repetitions):
    tracemalloc.start()

    start = time.perf_counter()
    last_value = None

    for _ in range(repetitions):
        last_value = function(structure, position)

    end = time.perf_counter()

    _, peak = tracemalloc.get_traced_memory()
    tracemalloc.stop()

    total_time = end - start
    average_time = total_time / repetitions

    return last_value, total_time, average_time, peak


def kb(value):
    return value / 1024.0


def run_metrics(sort_function, data):

    start = time.perf_counter()
    _, comparisons, swaps = sort_function(data)
    end = time.perf_counter()

    return end - start, comparisons, swaps

