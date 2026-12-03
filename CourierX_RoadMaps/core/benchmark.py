"""Reproducible algorithm benchmarks."""
import random, time
from algorithms.sorting import merge_sort, insertion_sort
from algorithms.dijkstra import dijkstra
from algorithms.routing import nearest_neighbor, two_opt

def benchmark_sorting(sizes=(100, 500, 1000), trials=3, seed=7):
    rng = random.Random(seed); rows = []
    for n in sizes:
        data = [{"rank": rng.randrange(1000), "id": i} for i in range(n)]
        for name, fn in [("Merge Sort", merge_sort), ("Insertion Sort", insertion_sort)]:
            elapsed = []
            for _ in range(trials):
                t = time.perf_counter(); fn(data, key=lambda x: x["rank"]); elapsed.append(time.perf_counter()-t)
            rows.append({"algorithm": name, "input_size": n, "avg_seconds": sum(elapsed)/len(elapsed)})
    return rows
