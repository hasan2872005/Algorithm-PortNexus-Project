
from Case_2.hybrid_dispatch import (
    hybrid_naive,
    hybrid_optimized
)

indivisible = [
    {"name": "Diesel Turbine A", "weight": 60, "value": 180},
    {"name": "Battery B", "weight": 50, "value": 140},
    {"name": "Battery C", "weight": 50, "value": 140}
]

divisible = [
    {"name": "Solar Feed", "weight": 30, "value": 60},
    {"name": "Wind Feed", "weight": 40, "value": 40}
]

capacity = 100

algorithms = [
    ("Naive", hybrid_naive),
    ("Optimized", hybrid_optimized)
]

for name, algorithm in algorithms:

    result = algorithm(
        indivisible,
        divisible,
        capacity
    )

    print("\n", "=" * 35)
    print(name)
    print("=" * 35)

    print("Best Allocation:")

    for item in result["selected_resources"]:
        print(item)

    print("Total Value:", result["total_value"])
    print("Subsets Checked:", result["subsets_checked"])
