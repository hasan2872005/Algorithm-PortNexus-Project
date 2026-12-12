
import random
import time
import statistics

from Case_2.zero_one_knapsack import (
    greedy_zero_one_knapsack,
    exhaustive_zero_one_knapsack
)


rng = random.Random(42)

number_of_tests = 100
n = 12

optimal_count = 0
gaps = []
greedy_times = []
exact_times = []

for test in range(number_of_tests):

    items = [
        {
            "name": f"Item_{i}",
            "weight": rng.randint(5, 30),
            "value": rng.randint(10, 150)
        }
        for i in range(n)
    ]

    capacity = rng.randint(40, 100)

    # Greedy execution
    start = time.perf_counter()

    greedy_result = greedy_zero_one_knapsack(
        items, capacity
    )

    greedy_times.append(time.perf_counter() - start)

    # Exact execution
    start = time.perf_counter()

    exact_result = exhaustive_zero_one_knapsack(
        items, capacity
    )

    exact_times.append(time.perf_counter() - start)

    greedy_value = greedy_result["total_value"]
    optimal_value = exact_result["total_value"]

    if greedy_value == optimal_value:
        optimal_count += 1

    gap = (
        (optimal_value - greedy_value) / optimal_value
    ) * 100 if optimal_value > 0 else 0

    gaps.append(gap)


print("0/1 KNAPSACK RANDOM STRESS TEST")
print("-" * 45)

print("Number of tests:", number_of_tests)
print("Items per test:", n)

print(
    "Greedy optimal cases:",
    optimal_count
)

print(
    "Greedy optimal percentage:",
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
    "Average Greedy time:",
    round(statistics.mean(greedy_times), 6),
    "seconds"
)

print(
    "Average Exact time:",
    round(statistics.mean(exact_times), 6),
    "seconds"
)

print("-" * 45)
print("All tests completed successfully!")
