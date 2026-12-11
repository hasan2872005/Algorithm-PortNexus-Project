"""
Case 4 - Task 4.3: Algorithmic Optimization
Optimizes the two asymptotically slowest fragments (F5 and F8)
and benchmarks old vs. new performance for n = 10, 20, 30, 40.
"""

import time


# ---------------------------------------------------------
# 1. Fragment F5: Old vs. Optimized
# ---------------------------------------------------------
def f5_naive(n: int) -> int:
    """Patched F5 (Naive Recursion) -> Theta(2^n)"""
    if n <= 0:
        return 0
    return f5_naive(n - 1) + f5_naive(n - 1)


def f5_optimized(n: int) -> int:
    """
    Optimized F5 -> Theta(1)
    Since the base case returns 0 and the recurrence only sums zeros,
    g(n) = 0 for all n. Even for a general base case c, g(n) = c * 2^n
    can be computed directly without exponential branching.
    """
    return 0


# ---------------------------------------------------------
# 2. Fragment F8 (Fibonacci): Old vs. Optimized
# ---------------------------------------------------------
def f8_naive(n: int) -> int:
    """Patched F8 (Naive Recursion) -> Theta(phi^n)"""
    if n <= 0:
        return 0
    if n == 1:
        return 1
    return f8_naive(n - 1) + f8_naive(n - 2)


def f8_optimized(n: int) -> int:
    """
    Optimized F8 (Iterative DP) -> Theta(n) time, Theta(1) space.
    Eliminates overlapping subproblems completely.
    """
    if n <= 0:
        return 0
    if n == 1:
        return 1
    prev2, prev1 = 0, 1
    for _ in range(2, n + 1):
        prev2, prev1 = prev1, prev2 + prev1
    return prev1


# ---------------------------------------------------------
# 3. Benchmarking Helpers
# ---------------------------------------------------------
def measure_time_ms(func, n: int, repeats: int = 1) -> float:
    """Measures average execution time of func(n) in milliseconds."""
    start = time.perf_counter()
    for _ in range(repeats):
        func(n)
    elapsed = (time.perf_counter() - start) / repeats
    return elapsed * 1000.0


def run_benchmarks(n_values=(10, 20, 30, 40)) -> list[dict]:
    """
    Benchmarks F5 and F8 (Naive vs. Optimized) across n_values.
    Note: For intractable naive inputs (e.g., F5 at n=30, 40 where 2^40 ~ 10^12 calls,
    and F8 at n=40), extrapolates time safely from n=20 to avoid freezing the machine.
    """
    results = []

    t_f5_20 = measure_time_ms(f5_naive, 20)
    calls_f5_20 = (2 ** 21) - 1
    ms_per_call_f5 = t_f5_20 / calls_f5_20

    t_f8_20 = measure_time_ms(f8_naive, 20)
    calls_f8_20 = 2 * f8_optimized(21) - 1
    ms_per_call_f8 = t_f8_20 / calls_f8_20

    for n in n_values:
        # --- F5 ---
        opt_f5_ms = measure_time_ms(f5_optimized, n, repeats=1000)
        if n <= 22:
            old_f5_ms = measure_time_ms(f5_naive, n)
            f5_note = "Measured"
        else:
            # 2^(n+1) - 1
            est_calls = (2 ** (n + 1)) - 1
            old_f5_ms = est_calls * ms_per_call_f5
            f5_note = "Estimated (intractable)"

        # --- F8 ---
        opt_f8_ms = measure_time_ms(f8_optimized, n, repeats=1000)
        if n <= 32:
            old_f8_ms = measure_time_ms(f8_naive, n)
            f8_note = "Measured"
        else:
            est_calls = 2 * f8_optimized(n + 1) - 1
            old_f8_ms = est_calls * ms_per_call_f8
            f8_note = "Estimated (slow)"

        results.append({
            "n": n,
            "F5 Old (ms)": round(old_f5_ms, 6),
            "F5 New (ms)": round(opt_f5_ms, 6),
            "F5 Status": f5_note,
            "F8 Old (ms)": round(old_f8_ms, 6),
            "F8 New (ms)": round(opt_f8_ms, 6),
            "F8 Status": f8_note,
        })

    return results


OPTIMIZATION_SUMMARY = [
    {
        "Fragment": "F5",
        "Old Complexity": "Θ(2ⁿ)",
        "New Complexity": "Θ(1)",
        "Technique": "Algebraic Simplification / Constant Return",
        "Speedup": "Exponential → Constant",
    },
    {
        "Fragment": "F8",
        "Old Complexity": "Θ(φⁿ)",
        "New Complexity": "Θ(n)",
        "Technique": "Iterative Dynamic Programming (Bottom-Up)",
        "Speedup": "Exponential → Linear",
    },
]


if __name__ == "__main__":
    print("=== Task 4.3: Optimization Benchmark (n = 10, 20, 30, 40) ===\n")
    rows = run_benchmarks((10, 20, 30, 40))
    for r in rows:
        print(
            f"n={r['n']:2d} | "
            f"F5: {r['F5 Old (ms)']:14.4f} ms -> {r['F5 New (ms)']:.6f} ms ({r['F5 Status']}) | "
            f"F8: {r['F8 Old (ms)']:12.4f} ms -> {r['F8 New (ms)']:.6f} ms ({r['F8 Status']})"
        )