
from Case_2.hybrid_dispatch import hybrid_heuristic

indivisible = [
    {"name": "Diesel Turbine A", "weight": 60, "value": 180},
    {"name": "Battery B", "weight": 50, "value": 140},
    {"name": "Battery C", "weight": 50, "value": 140}
]

divisible = [
    {"name": "Solar Feed", "weight": 30, "value": 60},
    {"name": "Wind Feed", "weight": 40, "value": 40}
]

result = hybrid_heuristic(
    indivisible,
    divisible,
    capacity=100
)

print("HYBRID HEURISTIC TEST")
print("-" * 40)

for item in result["selected_resources"]:
    print(item)

print("Total Value:", result["total_value"])
print("Algorithm:", result["algorithm"])
print("Guaranteed Optimal:", result["guaranteed_optimal"])
