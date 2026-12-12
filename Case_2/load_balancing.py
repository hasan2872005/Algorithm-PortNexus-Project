
from itertools import product


def sequential_greedy(items, capacity1, capacity2):
    """
    Fill Substation 1 first using ratio-greedy,
    then fill Substation 2 using remaining items.
    """

    if capacity1 < 0 or capacity2 < 0:
        raise ValueError("Capacities cannot be negative.")

    for item in items:
        if item["weight"] <= 0:
            raise ValueError("Item weight must be positive.")
        if item["value"] < 0:
            raise ValueError("Item value cannot be negative.")

    sorted_items = sorted(
        items,
        key=lambda item: item["value"] / item["weight"],
        reverse=True
    )

    station1 = []
    station2 = []
    remaining_items = []

    weight1 = 0
    weight2 = 0
    value1 = 0
    value2 = 0

    # Fill Substation 1
    for item in sorted_items:

        if weight1 + item["weight"] <= capacity1:
            station1.append(item)
            weight1 += item["weight"]
            value1 += item["value"]

        else:
            remaining_items.append(item)

    # Fill Substation 2 using remaining items
    for item in remaining_items:

        if weight2 + item["weight"] <= capacity2:
            station2.append(item)
            weight2 += item["weight"]
            value2 += item["value"]

    return {
        "station1": station1,
        "station2": station2,
        "weight1": weight1,
        "weight2": weight2,
        "total_value": value1 + value2
    }


def exhaustive_load_balancing(items, capacity1, capacity2):
    """
    Check all 3^n assignments:
    0 = Offline
    1 = Substation 1
    2 = Substation 2
    """

    if capacity1 < 0 or capacity2 < 0:
        raise ValueError("Capacities cannot be negative.")

    for item in items:
        if item["weight"] <= 0:
            raise ValueError("Item weight must be positive.")
        if item["value"] < 0:
            raise ValueError("Item value cannot be negative.")

    best_value = 0
    best_station1 = []
    best_station2 = []

    assignments_checked = 0

    n = len(items)

    for assignment in product((0, 1, 2), repeat=n):

        assignments_checked += 1

        station1 = []
        station2 = []

        weight1 = 0
        weight2 = 0
        total_value = 0

        for i, choice in enumerate(assignment):

            item = items[i]

            if choice == 1:
                weight1 += item["weight"]
                total_value += item["value"]
                station1.append(item)

            elif choice == 2:
                weight2 += item["weight"]
                total_value += item["value"]
                station2.append(item)

        if (
            weight1 <= capacity1
            and weight2 <= capacity2
            and total_value > best_value
        ):
            best_value = total_value
            best_station1 = station1
            best_station2 = station2

    return {
        "station1": best_station1,
        "station2": best_station2,
        "total_value": best_value,
        "assignments_checked": assignments_checked
    }


def fractional_upper_bound(items, capacity1, capacity2):
    """
    Upper bound: assume all items are divisible
    and use the combined capacity.
    """

    combined_capacity = capacity1 + capacity2

    sorted_items = sorted(
        items,
        key=lambda item: item["value"] / item["weight"],
        reverse=True
    )

    remaining = combined_capacity
    total_value = 0

    for item in sorted_items:

        if remaining <= 0:
            break

        taken = min(item["weight"], remaining)

        gained_value = (
            taken / item["weight"]
        ) * item["value"]

        total_value += gained_value
        remaining -= taken

    return total_value
