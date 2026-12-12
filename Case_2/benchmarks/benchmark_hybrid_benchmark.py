
import random
import time
import statistics

from Case_2.hybrid_dispatch import (
    hybrid_naive,
    hybrid_optimized
)


def generate_data(k, m, seed=42):

    rng = random.Random(seed)

    indivisible = [
        {
            "name": f"Fixed_{i}",
            "weight": rng.randint(5, 30),
            "value": rng.randint(20, 150)
        }
        for i in range(k)
    ]

    divisible = [
        {
            "name": f"Flexible_{i}",
            "weight": rng.randint(5, 30),
            "value": rng.randint(20, 150)
        }
        for i in range(m)
    ]

    return indivisible, divisible


def measure_time(algorithm, indivisible, divisible, capacity):

    times = []

    for _ in range(3):

        start = time.perf_counter()

        result = algorithm(
            indivisible,
            divisible,
            capacity
        )

        end = time.perf_counter()

        times.append(end - start)

    return statistics.median(times), result


print("HYBRID ALGORITHM BENCHMARK")
print("-" * 75)

print(
    f"{'k':<6}"
    f"{'m':<8}"
    f"{'Naive (s)':<16}"
    f"{'Optimized (s)':<18}"
    f"{'Speedup':<12}"
)

for k, m in [(4, 100), (6, 300), (8, 500)]:

    indivisible, divisible = generate_data(k, m)

    capacity = 100

    naive_time, naive_result = measure_time(
        hybrid_naive,
        indivisible,
        divisible,
        capacity
    )

    optimized_time, optimized_result = measure_time(
        hybrid_optimized,
        indivisible,
        divisible,
        capacity
    )

    speedup = naive_time / optimized_time

    print(
        f"{k:<6}"
        f"{m:<8}"
        f"{naive_time:<16.6f}"
        f"{optimized_time:<18.6f}"
        f"{speedup:.2f}x"
    )

    assert abs(
        naive_result["total_value"]
        - optimized_result["total_value"]
    ) < 1e-9, "The algorithms produced different answers!"

print("-" * 75)
print("All correctness checks passed!")
