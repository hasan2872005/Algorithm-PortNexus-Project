
def calculate_ratio(resource):
    """Calculate the value gained per unit of capacity."""
    return resource["value"] / resource["weight"]


def fractional_knapsack(resources, capacity, strategy="ratio"):
    """
    Solve the Fractional Knapsack problem using a greedy strategy.

    Strategies:
    1. ratio: Highest value/weight ratio
    2. value: Highest total value
    3. weight: Lowest weight
    """

    if capacity < 0:
        raise ValueError("Capacity cannot be negative.")

    if strategy not in ("ratio", "value", "weight"):
        raise ValueError("Invalid strategy.")

    for resource in resources:
        if resource["weight"] <= 0:
            raise ValueError("Resource weight must be positive.")
        if resource["value"] < 0:
            raise ValueError("Resource value cannot be negative.")

    # Sort resources according to the selected strategy
    if strategy == "ratio":
        sorted_resources = sorted(
            resources,
            key=calculate_ratio,
            reverse=True
        )

    elif strategy == "value":
        sorted_resources = sorted(
            resources,
            key=lambda resource: resource["value"],
            reverse=True
        )

    else:
        sorted_resources = sorted(
            resources,
            key=lambda resource: resource["weight"]
        )

    remaining_capacity = capacity
    total_value = 0
    selected_resources = []

    for resource in sorted_resources:

        if remaining_capacity == 0:
            break

        taken_weight = min(
            resource["weight"],
            remaining_capacity
        )

        fraction = taken_weight / resource["weight"]

        gained_value = resource["value"] * fraction

        selected_resources.append({
            "name": resource["name"],
            "taken_weight": taken_weight,
            "fraction": fraction,
            "gained_value": gained_value
        })

        total_value += gained_value
        remaining_capacity -= taken_weight

    return {
        "selected_resources": selected_resources,
        "total_value": total_value,
        "used_capacity": capacity - remaining_capacity,
        "remaining_capacity": remaining_capacity
    }
 