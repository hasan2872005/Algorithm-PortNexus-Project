
import random
import time

from Case_2.hybrid_dispatch import hybrid_optimized


def generate_data(k, m, seed=42):
    rng = random.Random(seed)

    indivisible = [
        {
            "name": f"Fixed_{i}",
            "weight": rng.randint(5, 30),
            "value": rng.randint(20, 150)
        }
        for i in range(k)
    ]

    divisible = [
        {
            "name": f"Flexible_{i}",
            "weight": rng.randint(5, 30),
            "value": rng.randint(20, 150)
        }
        for i in range(m)
    ]

    return indivisible, divisible


k = 20
m = 100_000
capacity = 100

indivisible, divisible = generate_data(k, m)

start = time.perf_counter()

result = hybrid_optimized(
    indivisible,
    divisible,
    capacity
)

end = time.perf_counter()

print("LARGE HYBRID TEST")
print("-" * 40)
print("Indivisible resources:", k)
print("Divisible resources:", m)
print("Subsets checked:", result["subsets_checked"])
print("Best total value:", result["total_value"])
print("Execution time:", round(end - start, 4), "seconds")
