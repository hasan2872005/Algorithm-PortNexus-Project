
from Case_2.zero_one_knapsack import (
    dynamic_programming_knapsack,
    branch_and_bound_knapsack
)

algorithms = [
    ("Dynamic Programming", dynamic_programming_knapsack),
    ("Branch and Bound", branch_and_bound_knapsack)
]

test_cases = [
    {
        "name": "Empty Items",
        "items": [],
        "capacity": 50,
        "expected": 0
    },
    {
        "name": "Zero Capacity",
        "items": [
            {"name": "A", "weight": 10, "value": 100}
        ],
        "capacity": 0,
        "expected": 0
    },
    {
        "name": "Item Exceeds Capacity",
        "items": [
            {"name": "A", "weight": 100, "value": 500}
        ],
        "capacity": 50,
        "expected": 0
    },
    {
        "name": "Zero Value",
        "items": [
            {"name": "A", "weight": 10, "value": 0},
            {"name": "B", "weight": 5, "value": 50}
        ],
        "capacity": 10,
        "expected": 50
    }
]

for algorithm_name, algorithm in algorithms:
    print(f"\n{algorithm_name}")
    print("-" * 40)

    for case in test_cases:
        result = algorithm(case["items"], case["capacity"])

        assert result["total_value"] == case["expected"]

        print(f"PASS: {case['name']}")

print("\nINVALID INPUT TESTS")
print("-" * 40)

for algorithm_name, algorithm in algorithms:
    try:
        algorithm([], -1)
        raise AssertionError(f"{algorithm_name} accepted negative capacity!")
    except ValueError:
        print(f"PASS: {algorithm_name} rejects negative capacity")

    try:
        algorithm(
            [{"name": "Invalid", "weight": 0, "value": 100}],
            50
        )
        raise AssertionError(f"{algorithm_name} accepted zero weight!")
    except ValueError:
        print(f"PASS: {algorithm_name} rejects zero weight")

print("\nALL EDGE CASES PASSED!")
