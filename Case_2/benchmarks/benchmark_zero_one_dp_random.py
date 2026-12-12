
import random
import time
from Case_2.zero_one_knapsack import (
    exhaustive_zero_one_knapsack,
    dynamic_programming_knapsack
)

rng = random.Random(42)

number_of_tests = 100
dp_times = []
exact_times = []

for test in range(number_of_tests):

    n = 12

    items = [
        {
            "name": f"Item_{i}",
            "weight": rng.randint(1, 30),
            "value": rng.randint(10, 150)
        }
        for i in range(n)
    ]

    capacity = rng.randint(30, 100)

    start = time.perf_counter()
    dp = dynamic_programming_knapsack(items, capacity)
    dp_times.append(time.perf_counter() - start)

    start = time.perf_counter()
    exact = exhaustive_zero_one_knapsack(items, capacity)
    exact_times.append(time.perf_counter() - start)

    assert dp["total_value"] == exact["total_value"]
    assert dp["total_weight"] <= capacity

print("DYNAMIC PROGRAMMING RANDOM TEST")
print("-" * 45)

print("Number of tests:", number_of_tests)
print("Items per test:", n)
print("DP optimal cases:", number_of_tests)
print("DP optimal percentage: 100%")

print(
    "Average DP time:",
    round(sum(dp_times) / number_of_tests, 6),
    "seconds"
)

print(
    "Average Exhaustive time:",
    round(sum(exact_times) / number_of_tests, 6),
    "seconds"
)

print("-" * 45)
print("ALL TESTS PASSED!")
