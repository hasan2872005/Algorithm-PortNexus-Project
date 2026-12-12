
from itertools import combinations
from bisect import bisect_right
from numbers import Real
import math


def _validate_capacity(capacity):
    if (
        isinstance(capacity, bool)
        or not isinstance(capacity, Real)
        or not math.isfinite(capacity)
        or capacity < 0
    ):
        raise ValueError("Capacity must be a non-negative finite number.")


def _validate_resources(resources):
    for resource in resources:

        if not isinstance(resource, dict):
            raise ValueError("Each resource must be a dictionary.")

        if not all(key in resource for key in ("name", "weight", "value")):
            raise ValueError("Each resource must contain name, weight, and value.")

        weight = resource["weight"]
        value = resource["value"]

        if (
            isinstance(weight, bool)
            or not isinstance(weight, Real)
            or not math.isfinite(weight)
            or weight <= 0
        ):
            raise ValueError("Resource weight must be a positive finite number.")

        if (
            isinstance(value, bool)
            or not isinstance(value, Real)
            or not math.isfinite(value)
            or value < 0
        ):
            raise ValueError("Resource value must be a non-negative finite number.")


def fractional_fill(resources, capacity):
    """Fill remaining capacity using divisible resources."""

    _validate_capacity(capacity)
    _validate_resources(resources)

    sorted_resources = sorted(
        resources,
        key=lambda r: r["value"] / r["weight"],
        reverse=True
    )

    remaining = capacity
    total_value = 0
    selected = []

    for resource in sorted_resources:

        if remaining <= 0:
            break

        taken = min(resource["weight"], remaining)
        fraction = taken / resource["weight"]
        gained = fraction * resource["value"]

        selected.append({
            "name": resource["name"],
            "taken_weight": taken,
            "gained_value": gained
        })

        total_value += gained
        remaining -= taken

    return total_value, selected


def hybrid_naive(indivisible, divisible, capacity):
    """Exact hybrid algorithm using repeated sorting."""

    _validate_capacity(capacity)
    _validate_resources(indivisible)
    _validate_resources(divisible)

    best_value = 0
    best_solution = []
    subsets_checked = 0

    n = len(indivisible)

    for size in range(n + 1):

        for subset in combinations(indivisible, size):

            subsets_checked += 1

            used_capacity = sum(item["weight"] for item in subset)

            if used_capacity > capacity:
                continue

            fixed_value = sum(item["value"] for item in subset)
            remaining_capacity = capacity - used_capacity

            divisible_value, divisible_selected = fractional_fill(
                divisible,
                remaining_capacity
            )

            total_value = fixed_value + divisible_value

            if total_value > best_value:

                best_value = total_value

                best_solution = [
                    {
                        "name": item["name"],
                        "taken_weight": item["weight"],
                        "gained_value": item["value"]
                    }
                    for item in subset
                ] + divisible_selected

    return {
        "total_value": best_value,
        "selected_resources": best_solution,
        "subsets_checked": subsets_checked
    }


def prepare_divisible_resources(resources):
    """Sort divisible resources and build prefix arrays."""

    _validate_resources(resources)

    sorted_resources = sorted(
        resources,
        key=lambda r: r["value"] / r["weight"],
        reverse=True
    )

    prefix_weights = [0]
    prefix_values = [0]

    for resource in sorted_resources:

        prefix_weights.append(
            prefix_weights[-1] + resource["weight"]
        )

        prefix_values.append(
            prefix_values[-1] + resource["value"]
        )

    return sorted_resources, prefix_weights, prefix_values


def optimized_fractional_fill(
    resources,
    prefix_weights,
    prefix_values,
    capacity
):
    """Find the best divisible allocation using binary search."""

    _validate_capacity(capacity)

    if capacity <= 0:
        return 0, []

    index = bisect_right(prefix_weights, capacity) - 1

    total_value = prefix_values[index]
    remaining = capacity - prefix_weights[index]

    selected = []

    for i in range(index):

        resource = resources[i]

        selected.append({
            "name": resource["name"],
            "taken_weight": resource["weight"],
            "gained_value": resource["value"]
        })

    if index < len(resources) and remaining > 0:

        resource = resources[index]
        taken = remaining

        gained = (
            taken / resource["weight"]
        ) * resource["value"]

        total_value += gained

        selected.append({
            "name": resource["name"],
            "taken_weight": taken,
            "gained_value": gained
        })

    return total_value, selected


def hybrid_optimized(indivisible, divisible, capacity):
    """Optimized exact hybrid algorithm."""

    _validate_capacity(capacity)
    _validate_resources(indivisible)
    _validate_resources(divisible)

    resources, prefix_weights, prefix_values = (
        prepare_divisible_resources(divisible)
    )

    best_value = -1
    best_subset = ()
    best_remaining = capacity
    subsets_checked = 0

    n = len(indivisible)

    for size in range(n + 1):

        for subset in combinations(indivisible, size):

            subsets_checked += 1

            used_capacity = sum(item["weight"] for item in subset)

            if used_capacity > capacity:
                continue

            fixed_value = sum(item["value"] for item in subset)
            remaining_capacity = capacity - used_capacity

            index = bisect_right(
                prefix_weights,
                remaining_capacity
            ) - 1

            divisible_value = prefix_values[index]

            if index < len(resources):

                remaining = (
                    remaining_capacity - prefix_weights[index]
                )

                if remaining > 0:

                    resource = resources[index]

                    divisible_value += (
                        remaining / resource["weight"]
                    ) * resource["value"]

            total_value = fixed_value + divisible_value

            if total_value > best_value:

                best_value = total_value
                best_subset = subset
                best_remaining = remaining_capacity

    _, divisible_selected = optimized_fractional_fill(
        resources,
        prefix_weights,
        prefix_values,
        best_remaining
    )

    best_solution = [
        {
            "name": item["name"],
            "taken_weight": item["weight"],
            "gained_value": item["value"]
        }
        for item in best_subset
    ] + divisible_selected

    return {
        "total_value": best_value,
        "selected_resources": best_solution,
        "subsets_checked": subsets_checked
    }


def hybrid_heuristic(indivisible, divisible, capacity):
    """Fast heuristic without an optimality guarantee."""

    _validate_capacity(capacity)
    _validate_resources(indivisible)
    _validate_resources(divisible)

    sorted_items = sorted(
        indivisible,
        key=lambda item: item["value"] / item["weight"],
        reverse=True
    )

    selected_fixed = []
    used_capacity = 0
    fixed_value = 0

    for item in sorted_items:

        if used_capacity + item["weight"] <= capacity:

            selected_fixed.append({
                "name": item["name"],
                "taken_weight": item["weight"],
                "gained_value": item["value"]
            })

            used_capacity += item["weight"]
            fixed_value += item["value"]

    remaining_capacity = capacity - used_capacity

    divisible_value, divisible_selected = fractional_fill(
        divisible,
        remaining_capacity
    )

    greedy_value = fixed_value + divisible_value

    baseline_value, baseline_selected = fractional_fill(
        divisible,
        capacity
    )

    if baseline_value > greedy_value:
        best_value = baseline_value
        best_solution = baseline_selected

    else:
        best_value = greedy_value
        best_solution = selected_fixed + divisible_selected

    return {
        "total_value": best_value,
        "selected_resources": best_solution,
        "subsets_checked": 0,
        "algorithm": "Heuristic",
        "guaranteed_optimal": False
    }
