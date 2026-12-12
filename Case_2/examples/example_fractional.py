
from Case_2.fractional_knapsack import fractional_knapsack

# Official project example
resources = [
    {"name": "Diesel Turbine A", "weight": 60, "value": 180},
    {"name": "Battery B", "weight": 50, "value": 140},
    {"name": "Battery C", "weight": 50, "value": 140},
    {"name": "Solar Feed", "weight": 30, "value": 60},
    {"name": "Wind Feed", "weight": 40, "value": 40}
]

capacity = 100

strategies = {
    "ratio": "Highest Ratio",
    "value": "Highest Total Value",
    "weight": "Lowest Energy Intake"
}

for strategy, title in strategies.items():

    result = fractional_knapsack(
        resources,
        capacity,
        strategy
    )

    print("\n" + "=" * 45)
    print(title)
    print("=" * 45)

    for item in result["selected_resources"]:
        print(
            f'{item["name"]}: '
            f'Weight Taken = {item["taken_weight"]}, '
            f'Value Gained = {item["gained_value"]}'
        )

    print("Total Value:", result["total_value"])
    print("Used Capacity:", result["used_capacity"])
    print("Remaining Capacity:", result["remaining_capacity"])
