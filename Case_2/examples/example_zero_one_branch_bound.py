
from Case_2.zero_one_knapsack import (
    greedy_zero_one_knapsack,
    exhaustive_zero_one_knapsack,
    dynamic_programming_knapsack,
    branch_and_bound_knapsack
)

items = [
    {"name": "A", "weight": 10, "value": 60},
    {"name": "B", "weight": 20, "value": 100},
    {"name": "C", "weight": 30, "value": 120}
]

capacity = 50

greedy = greedy_zero_one_knapsack(items, capacity)
exhaustive = exhaustive_zero_one_knapsack(items, capacity)
dp = dynamic_programming_knapsack(items, capacity)
bnb = branch_and_bound_knapsack(items, capacity)

print("ZERO-ONE KNAPSACK ALGORITHM COMPARISON")
print("-" * 50)

print("Greedy Value:", greedy["total_value"])
print("Exhaustive Value:", exhaustive["total_value"])
print("Dynamic Programming Value:", dp["total_value"])
print("Branch and Bound Value:", bnb["total_value"])

print("\nBranch and Bound Details")
print("-" * 50)

print("Selected Items:", [
    item["name"] for item in bnb["selected_items"]
])
print("Total Weight:", bnb["total_weight"])
print("Nodes Explored:", bnb["nodes_explored"])
print("Branches Pruned:", bnb["branches_pruned"])

print("\nVALIDATION")
print("-" * 50)

assert bnb["total_value"] == exhaustive["total_value"]
assert bnb["total_value"] == dp["total_value"]
assert bnb["total_weight"] <= capacity

print("PASS: Branch and Bound matches Exhaustive Search!")
print("PASS: Branch and Bound matches Dynamic Programming!")
