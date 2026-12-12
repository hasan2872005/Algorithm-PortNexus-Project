
from Case_2.zero_one_knapsack import (
    greedy_zero_one_knapsack,
    exhaustive_zero_one_knapsack,
    dynamic_programming_knapsack
)

items = [
    {"name": "A", "weight": 10, "value": 60},
    {"name": "B", "weight": 20, "value": 100},
    {"name": "C", "weight": 30, "value": 120}
]

capacity = 50

greedy = greedy_zero_one_knapsack(items, capacity)
exact = exhaustive_zero_one_knapsack(items, capacity)
dp = dynamic_programming_knapsack(items, capacity)

print("ZERO-ONE KNAPSACK COMPARISON")
print("-" * 45)

print("Greedy Value:", greedy["total_value"])
print("Exhaustive Value:", exact["total_value"])
print("Dynamic Programming Value:", dp["total_value"])

print("\nDP Selected Items:")
print([item["name"] for item in dp["selected_items"]])

print("\nDP Total Weight:", dp["total_weight"])

print("\nVALIDATION")
print("-" * 45)

assert dp["total_value"] == exact["total_value"]
assert dp["total_weight"] <= capacity

print("PASS: DP matches Exhaustive Search!")
