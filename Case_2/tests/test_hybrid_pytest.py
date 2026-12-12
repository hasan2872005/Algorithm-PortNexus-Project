
import random
import pytest

from Case_2.hybrid_dispatch import (
    hybrid_naive,
    hybrid_optimized,
    hybrid_heuristic
)


@pytest.fixture
def sample_indivisible():
    return [
        {"name": "A", "weight": 60, "value": 180},
        {"name": "B", "weight": 50, "value": 140},
        {"name": "C", "weight": 50, "value": 140}
    ]


@pytest.fixture
def sample_divisible():
    return [
        {"name": "Solar", "weight": 30, "value": 60},
        {"name": "Wind", "weight": 40, "value": 40}
    ]


def test_naive_optimal_solution(sample_indivisible, sample_divisible):
    result = hybrid_naive(sample_indivisible, sample_divisible, 100)

    assert result["total_value"] == pytest.approx(280)
    assert result["subsets_checked"] == 8


def test_optimized_matches_naive(sample_indivisible, sample_divisible):
    naive = hybrid_naive(sample_indivisible, sample_divisible, 100)
    optimized = hybrid_optimized(sample_indivisible, sample_divisible, 100)

    assert optimized["total_value"] == pytest.approx(
        naive["total_value"]
    )


def test_optimized_subset_count(sample_indivisible, sample_divisible):
    result = hybrid_optimized(sample_indivisible, sample_divisible, 100)

    assert result["subsets_checked"] == 8


def test_heuristic_is_not_marked_optimal(
    sample_indivisible, sample_divisible
):
    result = hybrid_heuristic(sample_indivisible, sample_divisible, 100)

    assert result["guaranteed_optimal"] is False
    assert result["algorithm"] == "Heuristic"


def test_heuristic_does_not_exceed_optimal(
    sample_indivisible, sample_divisible
):
    exact = hybrid_optimized(sample_indivisible, sample_divisible, 100)
    heuristic = hybrid_heuristic(sample_indivisible, sample_divisible, 100)

    assert heuristic["total_value"] <= exact["total_value"] + 1e-9


def test_empty_resources():
    naive = hybrid_naive([], [], 100)
    optimized = hybrid_optimized([], [], 100)
    heuristic = hybrid_heuristic([], [], 100)

    assert naive["total_value"] == 0
    assert optimized["total_value"] == 0
    assert heuristic["total_value"] == 0


def test_zero_capacity():
    indivisible = [
        {"name": "A", "weight": 10, "value": 100}
    ]

    divisible = [
        {"name": "Solar", "weight": 20, "value": 50}
    ]

    assert hybrid_naive(indivisible, divisible, 0)["total_value"] == 0
    assert hybrid_optimized(indivisible, divisible, 0)["total_value"] == 0
    assert hybrid_heuristic(indivisible, divisible, 0)["total_value"] == 0


def test_resources_exceed_capacity():
    indivisible = [
        {"name": "A", "weight": 100, "value": 500}
    ]

    divisible = [
        {"name": "Solar", "weight": 100, "value": 200}
    ]

    naive = hybrid_naive(indivisible, divisible, 10)
    optimized = hybrid_optimized(indivisible, divisible, 10)

    assert naive["total_value"] == pytest.approx(20)
    assert optimized["total_value"] == pytest.approx(20)


def test_random_cases():
    random.seed(42)

    for _ in range(100):
        indivisible = [
            {
                "name": f"Fixed {i}",
                "weight": random.randint(5, 30),
                "value": random.randint(10, 150)
            }
            for i in range(8)
        ]

        divisible = [
            {
                "name": f"Feed {i}",
                "weight": random.randint(5, 30),
                "value": random.randint(10, 100)
            }
            for i in range(10)
        ]

        capacity = random.randint(30, 100)

        naive = hybrid_naive(indivisible, divisible, capacity)
        optimized = hybrid_optimized(indivisible, divisible, capacity)
        heuristic = hybrid_heuristic(indivisible, divisible, capacity)

        assert optimized["total_value"] == pytest.approx(
            naive["total_value"]
        )

        assert heuristic["total_value"] <= (
            optimized["total_value"] + 1e-9
        )

@pytest.mark.parametrize(
    "capacity",
    [-1, -10, float("inf"), float("nan")]
)
def test_invalid_capacity(capacity):
    with pytest.raises(ValueError):
        hybrid_naive([], [], capacity)

    with pytest.raises(ValueError):
        hybrid_optimized([], [], capacity)

    with pytest.raises(ValueError):
        hybrid_heuristic([], [], capacity)


@pytest.mark.parametrize(
    "weight",
    [0, -5, float("inf"), float("nan")]
)
def test_invalid_resource_weight(weight):
    items = [{"name": "A", "weight": weight, "value": 100}]

    with pytest.raises(ValueError):
        hybrid_naive(items, [], 100)

    with pytest.raises(ValueError):
        hybrid_optimized(items, [], 100)

    with pytest.raises(ValueError):
        hybrid_heuristic(items, [], 100)


@pytest.mark.parametrize(
    "value",
    [-10, float("inf"), float("nan")]
)
def test_invalid_resource_value(value):
    items = [{"name": "A", "weight": 10, "value": value}]

    with pytest.raises(ValueError):
        hybrid_naive(items, [], 100)

    with pytest.raises(ValueError):
        hybrid_optimized(items, [], 100)

    with pytest.raises(ValueError):
        hybrid_heuristic(items, [], 100)


def test_missing_resource_fields():
    items = [{"name": "A", "weight": 10}]

    with pytest.raises(ValueError):
        hybrid_naive(items, [], 100)


def test_invalid_resource_type():
    items = ["invalid resource"]

    with pytest.raises(ValueError):
        hybrid_optimized(items, [], 100)


def test_fractional_fill_validation():
    from Case_2.hybrid_dispatch import fractional_fill

    with pytest.raises(ValueError):
        fractional_fill(
            [{"name": "A", "weight": 0, "value": 100}],
            50
        )
