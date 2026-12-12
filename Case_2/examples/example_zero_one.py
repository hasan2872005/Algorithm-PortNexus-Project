
from Case_2.zero_one_knapsack import (
    greedy_zero_one_knapsack,
    exhaustive_zero_one_knapsack
)


items = [
    {"name": "Item A", "weight": 10, "value": 60},
    {"name": "Item B", "weight": 20, "value": 100},
    {"name": "Item C", "weight": 30, "value": 120}
]

capacity = 50


greedy = greedy_zero_one_knapsack(items, capacity)

exact = exhaustive_zero_one_knapsack(items, capacity)

print("GREEDY RESULT")
print("-" * 35)

for item in greedy["selected_items"]:
    print(item)

print("Total Value:", greedy["total_value"])

print("\nEXACT RESULT")
print("-" * 35)

for item in exact["selected_items"]:
    print(item)

print("Total Value:", exact["total_value"])
print("Subsets Checked:", exact["subsets_checked"])

print("\nOPTIMALITY GAP")

gap = (
    (exact["total_value"] - greedy["total_value"])
    / exact["total_value"]
) * 100

print(f"{gap:.2f}%")
