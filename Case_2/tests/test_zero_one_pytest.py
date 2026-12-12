
import pytest

from Case_2.zero_one_knapsack import (
    greedy_zero_one_knapsack,
    exhaustive_zero_one_knapsack,
    dynamic_programming_knapsack,
    branch_and_bound_knapsack
)


@pytest.fixture
def sample_items():
    return [
        {"name": "A", "weight": 10, "value": 60},
        {"name": "B", "weight": 20, "value": 100},
        {"name": "C", "weight": 30, "value": 120}
    ]


def test_greedy_counterexample(sample_items):
    result = greedy_zero_one_knapsack(sample_items, 50)

    assert result["total_value"] == 160


def test_exhaustive_optimal_solution(sample_items):
    result = exhaustive_zero_one_knapsack(sample_items, 50)

    assert result["total_value"] == 220
    assert result["total_weight"] == 50


def test_dp_matches_exhaustive(sample_items):
    dp = dynamic_programming_knapsack(sample_items, 50)
    exact = exhaustive_zero_one_knapsack(sample_items, 50)

    assert dp["total_value"] == exact["total_value"]


def test_branch_and_bound_matches_exhaustive(sample_items):
    bnb = branch_and_bound_knapsack(sample_items, 50)
    exact = exhaustive_zero_one_knapsack(sample_items, 50)

    assert bnb["total_value"] == exact["total_value"]


def test_dp_and_bnb_match(sample_items):
    dp = dynamic_programming_knapsack(sample_items, 50)
    bnb = branch_and_bound_knapsack(sample_items, 50)

    assert dp["total_value"] == bnb["total_value"]


@pytest.mark.parametrize("algorithm", [
    dynamic_programming_knapsack,
    branch_and_bound_knapsack
])
def test_empty_items(algorithm):
    result = algorithm([], 50)

    assert result["total_value"] == 0
    assert result["selected_items"] == []


@pytest.mark.parametrize("algorithm", [
    dynamic_programming_knapsack,
    branch_and_bound_knapsack
])
def test_zero_capacity(algorithm):
    items = [{"name": "A", "weight": 10, "value": 100}]

    result = algorithm(items, 0)

    assert result["total_value"] == 0


@pytest.mark.parametrize("algorithm", [
    dynamic_programming_knapsack,
    branch_and_bound_knapsack
])
def test_item_exceeds_capacity(algorithm):
    items = [{"name": "A", "weight": 100, "value": 500}]

    result = algorithm(items, 50)

    assert result["total_value"] == 0


@pytest.mark.parametrize("algorithm", [
    dynamic_programming_knapsack,
    branch_and_bound_knapsack
])
def test_negative_capacity(algorithm):
    with pytest.raises(ValueError):
        algorithm([], -1)


@pytest.mark.parametrize("algorithm", [
    dynamic_programming_knapsack,
    branch_and_bound_knapsack
])
def test_zero_weight_rejected(algorithm):
    items = [{"name": "A", "weight": 0, "value": 100}]

    with pytest.raises(ValueError):
        algorithm(items, 50)

import random


def test_random_cases():
    random.seed(42)

    for _ in range(100):
        items = [
            {
                "name": f"Item {i}",
                "weight": random.randint(1, 30),
                "value": random.randint(10, 150)
            }
            for i in range(12)
        ]

        capacity = random.randint(30, 100)

        exact = exhaustive_zero_one_knapsack(items, capacity)
        dp = dynamic_programming_knapsack(items, capacity)
        bnb = branch_and_bound_knapsack(items, capacity)

        assert dp["total_value"] == exact["total_value"]
        assert bnb["total_value"] == exact["total_value"]

        assert dp["total_weight"] <= capacity
        assert bnb["total_weight"] <= capacity

