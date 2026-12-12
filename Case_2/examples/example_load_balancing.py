
from Case_2.load_balancing import (
    sequential_greedy,
    exhaustive_load_balancing,
    fractional_upper_bound
)

items = [
    {"name": "Load A", "weight": 10, "value": 60},
    {"name": "Load B", "weight": 20, "value": 100},
    {"name": "Load C", "weight": 30, "value": 120},
    {"name": "Load D", "weight": 15, "value": 75},
    {"name": "Load E", "weight": 25, "value": 100}
]

capacity1 = 40
capacity2 = 40


# Sequential Greedy
greedy = sequential_greedy(
    items, capacity1, capacity2
)

# Exhaustive Search
exact = exhaustive_load_balancing(
    items, capacity1, capacity2
)

# Fractional Upper Bound
upper_bound = fractional_upper_bound(
    items, capacity1, capacity2
)


print("SEQUENTIAL GREEDY")
print("-" * 40)

print("Substation 1:", [
    item["name"] for item in greedy["station1"]
])

print("Substation 2:", [
    item["name"] for item in greedy["station2"]
])

print("Total Value:", greedy["total_value"])


print("\nEXHAUSTIVE SEARCH")
print("-" * 40)

print("Substation 1:", [
    item["name"] for item in exact["station1"]
])

print("Substation 2:", [
    item["name"] for item in exact["station2"]
])

print("Total Value:", exact["total_value"])
print("Assignments Checked:", exact["assignments_checked"])


print("\nFRACTIONAL UPPER BOUND")
print("-" * 40)

print("Upper Bound:", upper_bound)


print("\nCOMPARISON")
print("-" * 40)

print(
    "Greedy Gap:",
    exact["total_value"] - greedy["total_value"]
)

print(
    "Upper Bound Gap:",
    upper_bound - exact["total_value"]
)
