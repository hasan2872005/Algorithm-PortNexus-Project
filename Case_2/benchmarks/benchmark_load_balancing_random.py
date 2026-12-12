
import random
import time
import statistics

from Case_2.load_balancing import (
    sequential_greedy,
    exhaustive_load_balancing,
    fractional_upper_bound
)

rng = random.Random(42)

number_of_tests = 20
n = 12

optimal_count = 0
greedy_gaps = []
upper_bound_gaps = []

greedy_times = []
exact_times = []

for test in range(number_of_tests):

    items = [
        {
            "name": f"Load_{i}",
            "weight": rng.randint(5, 30),
            "value": rng.randint(20, 150)
        }
        for i in range(n)
    ]

    capacity1 = rng.randint(30, 80)
    capacity2 = rng.randint(30, 80)

    # Sequential Greedy
    start = time.perf_counter()

    greedy = sequential_greedy(
        items, capacity1, capacity2
    )

    greedy_times.append(time.perf_counter() - start)

    # Exhaustive Search
    start = time.perf_counter()

    exact = exhaustive_load_balancing(
        items, capacity1, capacity2
    )

    exact_times.append(time.perf_counter() - start)

    # Fractional Upper Bound
    upper_bound = fractional_upper_bound(
        items, capacity1, capacity2
    )

    greedy_value = greedy["total_value"]
    exact_value = exact["total_value"]

    if greedy_value == exact_value:
        optimal_count += 1

    gap = (
        (exact_value - greedy_value) / exact_value
    ) * 100 if exact_value > 0 else 0

    upper_gap = (
        (upper_bound - exact_value) / upper_bound
    ) * 100 if upper_bound > 0 else 0

    greedy_gaps.append(gap)
    upper_bound_gaps.append(upper_gap)


print("DUAL-SUBSTATION RANDOM TEST")
print("-" * 45)

print("Number of tests:", number_of_tests)
print("Items per test:", n)

print("Greedy optimal cases:", optimal_count)

print(
    "Greedy optimal percentage:",
    round(optimal_count / number_of_tests * 100, 2),
    "%"
)

print(
    "Average greedy gap:",
    round(statistics.mean(greedy_gaps), 2),
    "%"
)

print(
    "Maximum greedy gap:",
    round(max(greedy_gaps), 2),
    "%"
)

print(
    "Average upper bound gap:",
    round(statistics.mean(upper_bound_gaps), 2),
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
print("All tests completed!")
