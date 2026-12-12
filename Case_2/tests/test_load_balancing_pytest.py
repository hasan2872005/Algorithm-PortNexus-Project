
import random
import pytest

from Case_2.load_balancing import (
    sequential_greedy,
    exhaustive_load_balancing,
    fractional_upper_bound
)


@pytest.fixture
def sample_items():
    return [
        {"name": "A", "weight": 6, "value": 12},
        {"name": "B", "weight": 5, "value": 11},
        {"name": "C", "weight": 5, "value": 11}
    ]


def test_exhaustive_optimal_solution(sample_items):
    result = exhaustive_load_balancing(sample_items, 5, 5)

    assert result["total_value"] == 22
    assert result["assignments_checked"] == 27


def test_greedy_is_feasible(sample_items):
    result = sequential_greedy(sample_items, 5, 5)

    assert result["weight1"] <= 5
    assert result["weight2"] <= 5
    assert result["total_value"] <= 22


def test_greedy_does_not_exceed_optimal(sample_items):
    greedy = sequential_greedy(sample_items, 5, 5)
    exact = exhaustive_load_balancing(sample_items, 5, 5)

    assert greedy["total_value"] <= exact["total_value"]


def test_fractional_upper_bound(sample_items):
    exact = exhaustive_load_balancing(sample_items, 5, 5)
    upper_bound = fractional_upper_bound(sample_items, 5, 5)

    assert upper_bound >= exact["total_value"]


def test_empty_items():
    assert sequential_greedy([], 10, 10)["total_value"] == 0
    assert exhaustive_load_balancing([], 10, 10)["total_value"] == 0
    assert fractional_upper_bound([], 10, 10) == 0


def test_zero_capacities():
    items = [{"name": "A", "weight": 5, "value": 20}]

    greedy = sequential_greedy(items, 0, 0)
    exact = exhaustive_load_balancing(items, 0, 0)
    upper_bound = fractional_upper_bound(items, 0, 0)

    assert greedy["total_value"] == 0
    assert exact["total_value"] == 0
    assert upper_bound == 0


def test_items_exceed_capacities():
    items = [
        {"name": "A", "weight": 20, "value": 100},
        {"name": "B", "weight": 30, "value": 150}
    ]

    greedy = sequential_greedy(items, 5, 5)
    exact = exhaustive_load_balancing(items, 5, 5)

    assert greedy["total_value"] == 0
    assert exact["total_value"] == 0


def test_zero_value_item():
    items = [
        {"name": "A", "weight": 5, "value": 0},
        {"name": "B", "weight": 3, "value": 50}
    ]

    result = exhaustive_load_balancing(items, 5, 5)

    assert result["total_value"] == 50


@pytest.mark.parametrize("algorithm", [
    sequential_greedy,
    exhaustive_load_balancing
])
def test_negative_capacity_rejected(algorithm):
    with pytest.raises(ValueError):
        algorithm([], -1, 10)


@pytest.mark.parametrize("algorithm", [
    sequential_greedy,
    exhaustive_load_balancing
])
def test_zero_weight_rejected(algorithm):
    items = [{"name": "A", "weight": 0, "value": 100}]

    with pytest.raises(ValueError):
        algorithm(items, 10, 10)


def test_random_cases():
    random.seed(42)

    for _ in range(100):
        items = [
            {
                "name": f"Load {i}",
                "weight": random.randint(1, 20),
                "value": random.randint(10, 100)
            }
            for i in range(8)
        ]

        capacity1 = random.randint(15, 40)
        capacity2 = random.randint(15, 40)

        greedy = sequential_greedy(
            items, capacity1, capacity2
        )

        exact = exhaustive_load_balancing(
            items, capacity1, capacity2
        )

        upper_bound = fractional_upper_bound(
            items, capacity1, capacity2
        )

        assert greedy["total_value"] <= exact["total_value"]

        assert exact["total_value"] <= upper_bound + 1e-9

        assert greedy["weight1"] <= capacity1
        assert greedy["weight2"] <= capacity2

        assert sum(
            item["weight"] for item in exact["station1"]
        ) <= capacity1

        assert sum(
            item["weight"] for item in exact["station2"]
        ) <= capacity2
