
import random
import time
import statistics

from Case_2.hybrid_dispatch import (
    hybrid_optimized,
    hybrid_heuristic
)


rng = random.Random(42)

exact_times = []
heuristic_times = []
gaps = []
optimal_count = 0

number_of_tests = 20

for test in range(number_of_tests):

    k = 10
    m = 100
    capacity = 100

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

    start = time.perf_counter()
    exact_result = hybrid_optimized(
        indivisible, divisible, capacity
    )
    exact_times.append(time.perf_counter() - start)

    start = time.perf_counter()
    heuristic_result = hybrid_heuristic(
        indivisible, divisible, capacity
    )
    heuristic_times.append(time.perf_counter() - start)

    optimal_value = exact_result["total_value"]
    heuristic_value = heuristic_result["total_value"]

    if abs(optimal_value - heuristic_value) < 1e-9:
        optimal_count += 1

    gap = (
        (optimal_value - heuristic_value) / optimal_value
    ) * 100 if optimal_value > 0 else 0

    gaps.append(gap)


print("EXACT vs HEURISTIC COMPARISON")
print("-" * 45)

print("Number of tests:", number_of_tests)

print(
    "Heuristic optimal cases:",
    optimal_count
)

print(
    "Heuristic optimal percentage:",
    round(optimal_count / number_of_tests * 100, 2),
    "%"
)

print(
    "Average optimality gap:",
    round(statistics.mean(gaps), 2),
    "%"
)

print(
    "Maximum optimality gap:",
    round(max(gaps), 2),
    "%"
)

print(
    "Average Exact time:",
    round(statistics.mean(exact_times), 6),
    "seconds"
)

print(
    "Average Heuristic time:",
    round(statistics.mean(heuristic_times), 6),
    "seconds"
)
