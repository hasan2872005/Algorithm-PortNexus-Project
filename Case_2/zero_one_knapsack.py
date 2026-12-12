
def greedy_zero_one_knapsack(items, capacity):
    """
    Solve 0/1 Knapsack using value-to-weight ratio.
    Each item is either fully selected or rejected.
    """

    if capacity < 0:
        raise ValueError("Capacity cannot be negative.")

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

    selected = []
    total_weight = 0
    total_value = 0

    for item in sorted_items:

        if total_weight + item["weight"] <= capacity:

            selected.append(item)

            total_weight += item["weight"]
            total_value += item["value"]

    return {
        "selected_items": selected,
        "total_weight": total_weight,
        "total_value": total_value
    }


def exhaustive_zero_one_knapsack(items, capacity):
    """
    Find the optimal solution by checking every subset.
    """

    from itertools import combinations

    best_value = 0
    best_subset = []
    subsets_checked = 0

    n = len(items)

    for size in range(n + 1):

        for subset in combinations(items, size):

            subsets_checked += 1

            total_weight = sum(
                item["weight"] for item in subset
            )

            total_value = sum(
                item["value"] for item in subset
            )

            if (
                total_weight <= capacity
                and total_value > best_value
            ):
                best_value = total_value
                best_subset = list(subset)

    return {
        "selected_items": best_subset,
        "total_weight": sum(
            item["weight"] for item in best_subset
        ),
        "total_value": best_value,
        "subsets_checked": subsets_checked
    }

def dynamic_programming_knapsack(items, capacity):
    """
    Solve 0/1 Knapsack using Dynamic Programming.

    Time Complexity: O(n * W)
    Space Complexity: O(n * W)
    """

    if capacity < 0:
        raise ValueError("Capacity cannot be negative.")

    if not isinstance(capacity, int):
        raise ValueError("Capacity must be an integer.")

    for item in items:
        if item["weight"] <= 0:
            raise ValueError("Item weight must be positive.")
        if item["value"] < 0:
            raise ValueError("Item value cannot be negative.")
        if not isinstance(item["weight"], int):
            raise ValueError("Item weights must be integers.")

    n = len(items)

    # DP table
    dp = [
        [0] * (capacity + 1)
        for _ in range(n + 1)
    ]

    # Build the DP table
    for i in range(1, n + 1):
        weight = items[i - 1]["weight"]
        value = items[i - 1]["value"]

        for w in range(capacity + 1):

            # Do not select the item
            dp[i][w] = dp[i - 1][w]

            # Select the item if it fits
            if weight <= w:
                dp[i][w] = max(
                    dp[i][w],
                    value + dp[i - 1][w - weight]
                )

    # Reconstruct selected items
    selected_items = []
    remaining_capacity = capacity

    for i in range(n, 0, -1):
        if dp[i][remaining_capacity] != dp[i - 1][remaining_capacity]:
            item = items[i - 1]
            selected_items.append(item)
            remaining_capacity -= item["weight"]

    selected_items.reverse()

    return {
        "selected_items": selected_items,
        "total_weight": sum(
            item["weight"] for item in selected_items
        ),
        "total_value": dp[n][capacity]
    }

def branch_and_bound_knapsack(items, capacity):
    """
    Solve 0/1 Knapsack using Branch and Bound.

    Uses Fractional Knapsack to calculate an upper bound
    and prunes branches that cannot improve the best solution.
    """

    if capacity < 0:
        raise ValueError("Capacity cannot be negative.")

    for item in items:
        if item["weight"] <= 0:
            raise ValueError("Item weight must be positive.")
        if item["value"] < 0:
            raise ValueError("Item value cannot be negative.")

    # Sort items by value-to-weight ratio
    sorted_items = sorted(
        items,
        key=lambda item: item["value"] / item["weight"],
        reverse=True
    )

    n = len(sorted_items)

    best_value = 0
    best_weight = 0
    best_selection = []

    nodes_explored = 0
    branches_pruned = 0

    def calculate_upper_bound(index, current_weight, current_value):
        """
        Calculate the maximum possible value from this node
        using Fractional Knapsack as an upper bound.
        """

        if current_weight > capacity:
            return 0

        bound = current_value
        remaining_capacity = capacity - current_weight

        for j in range(index, n):
            item = sorted_items[j]

            if item["weight"] <= remaining_capacity:
                remaining_capacity -= item["weight"]
                bound += item["value"]
            else:
                bound += (
                    item["value"]
                    * remaining_capacity
                    / item["weight"]
                )
                break

        return bound

    def search(index, current_weight, current_value, selected):
        nonlocal best_value
        nonlocal best_weight
        nonlocal best_selection
        nonlocal nodes_explored
        nonlocal branches_pruned

        nodes_explored += 1

        # Update the best solution
        if current_value > best_value:
            best_value = current_value
            best_weight = current_weight
            best_selection = selected.copy()

        # Stop if all items have been considered
        if index == n:
            return

        # Calculate upper bound
        upper_bound = calculate_upper_bound(
            index,
            current_weight,
            current_value
        )

        # Prune if this branch cannot improve the best solution
        if upper_bound <= best_value:
            branches_pruned += 1
            return

        item = sorted_items[index]

        # Branch 1: Include the current item
        if current_weight + item["weight"] <= capacity:
            selected.append(item)

            search(
                index + 1,
                current_weight + item["weight"],
                current_value + item["value"],
                selected
            )

            selected.pop()

        # Branch 2: Exclude the current item
        search(
            index + 1,
            current_weight,
            current_value,
            selected
        )

    search(0, 0, 0, [])

    return {
        "selected_items": best_selection,
        "total_weight": best_weight,
        "total_value": best_value,
        "nodes_explored": nodes_explored,
        "branches_pruned": branches_pruned
    }
