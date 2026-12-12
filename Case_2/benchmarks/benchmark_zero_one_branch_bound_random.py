
import random
import time

from Case_2.zero_one_knapsack import (
    exhaustive_zero_one_knapsack,
    dynamic_programming_knapsack,
    branch_and_bound_knapsack
)

random.seed(42)

number_of_tests = 100
n = 12

bnb_times = []
exhaustive_times = []

optimal_cases = 0
total_nodes = 0
total_pruned = 0

for test in range(number_of_tests):

    items = [
        {
            "name": f"Item {i}",
            "weight": random.randint(1, 30),
            "value": random.randint(10, 150)
        }
        for i in range(n)
    ]

    capacity = random.randint(30, 100)

    start = time.perf_counter()
    exact = exhaustive_zero_one_knapsack(items, capacity)
    exhaustive_times.append(time.perf_counter() - start)

    start = time.perf_counter()
    bnb = branch_and_bound_knapsack(items, capacity)
    bnb_times.append(time.perf_counter() - start)

    dp = dynamic_programming_knapsack(items, capacity)

    assert bnb["total_value"] == exact["total_value"]
    assert bnb["total_value"] == dp["total_value"]
    assert bnb["total_weight"] <= capacity

    optimal_cases += 1
    total_nodes += bnb["nodes_explored"]
    total_pruned += bnb["branches_pruned"]

print("BRANCH AND BOUND RANDOM TEST")
print("-" * 50)

print("Number of tests:", number_of_tests)
print("Items per test:", n)
print("Optimal cases:", optimal_cases)
print("Optimal percentage:", f"{optimal_cases / number_of_tests * 100:.0f}%")

print("Average B&B time:", f"{sum(bnb_times) / number_of_tests:.6f} seconds")
print("Average Exhaustive time:", f"{sum(exhaustive_times) / number_of_tests:.6f} seconds")

print("Average nodes explored:", f"{total_nodes / number_of_tests:.2f}")
print("Average branches pruned:", f"{total_pruned / number_of_tests:.2f}")

print("-" * 50)
print("ALL TESTS PASSED!")
