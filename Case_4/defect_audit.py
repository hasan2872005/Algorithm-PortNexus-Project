"""
Case 4 - Task 4.2: Defect & Infinite-Loop Audit
Detects non-terminating / crashing fragments among F1-F9, demonstrates
the minimal failing inputs safely, and provides patched implementations.
"""


# ---------------------------------------------------------
# 1. Safe Simulations of Defective Fragments (لإثبات العطل بدون تهنيج)
# ---------------------------------------------------------
def f7_buggy_simulation(n: int, max_steps: int = 1000) -> str:
    """Simulates original F7 with a safety cap to detect the infinite loop."""
    steps = 0
    for _ in range(1, n + 1):
        j = 1
        while j <= n:
            steps += 1
            if steps >= max_steps:
                return f"INFINITE LOOP DETECTED (stopped at {max_steps} steps, j stuck at {j})"
            j = j // 2
    return f"Terminated in {steps} steps"


def f8_buggy_simulation(n: int, max_depth: int = 50) -> str:
    """Simulates original F8 with a depth guard to detect infinite recursion."""
    def helper(x: int, depth: int) -> int:
        if depth > max_depth:
            raise RecursionError(f"INFINITE RECURSION DETECTED (x reached {x})")
        if x == 1:
            return 1
        return helper(x - 1, depth + 1) + helper(x - 2, depth + 1)

    try:
        res = helper(n, 0)
        return f"Terminated with result {res}"
    except RecursionError as e:
        return str(e)


def f5_buggy_simulation(n: int, max_depth: int = 50) -> str:
    """Simulates original F5 with a depth guard to show negative-input crash."""
    def helper(x: int, depth: int) -> int:
        if depth > max_depth:
            raise RecursionError(f"INFINITE RECURSION DETECTED (x reached {x})")
        if x == 0:
            return 0
        return helper(x - 1, depth + 1) + helper(x - 1, depth + 1)

    try:
        res = helper(n, 0)
        return f"Terminated with result {res}"
    except RecursionError as e:
        return str(e)


# ---------------------------------------------------------
# 2. Patched (Corrected) Implementations
# ---------------------------------------------------------
def f7_fixed(n: int) -> int:
    """
    Fixed F7: Inner loop starts at n and halves down to 1.
    Returns exact work() count.
    Revised Complexity: Theta(n log n)
    """
    ops = 0
    for _ in range(1, n + 1):
        j = n
        while j >= 1:
            ops += 1  # work()
            j = j // 2
    return ops


def f8_fixed(n: int) -> tuple[int, int]:
    """
    Fixed F8: Handles n <= 0 and n == 1 base cases safely.
    Returns (fibonacci_value, total_recursive_calls).
    Revised Complexity: Theta(phi^n)
    """
    calls = 0

    def helper(x: int) -> int:
        nonlocal calls
        calls += 1
        if x <= 0:
            return 0
        if x == 1:
            return 1
        return helper(x - 1) + helper(x - 2)

    val = helper(n)
    return val, calls


def f5_fixed(n: int) -> tuple[int, int]:
    """
    Fixed F5: Guards against negative inputs using n <= 0.
    Returns (result_value, total_recursive_calls).
    Revised Complexity: Theta(2^n)
    """
    calls = 0

    def helper(x: int) -> int:
        nonlocal calls
        calls += 1
        if x <= 0:
            return 0
        return helper(x - 1) + helper(x - 1)

    val = helper(n)
    return val, calls


# ---------------------------------------------------------
# 3. Structured Defect Report (للعرض في Streamlit والتقرير)
# ---------------------------------------------------------
DEFECT_REPORT = [
    {
        "Fragment": "F7",
        "Defect Type": "Infinite Loop (Integer Division Trap)",
        "Minimal Failing Input": "n = 1",
        "Cause": "Starts at j = 1; j = j / 2 becomes 0, and 0 <= n remains true forever.",
        "Fix": "Start at j = n and loop while j >= 1 with j = j // 2.",
        "Revised Complexity": "Θ(n log n)",
    },
    {
        "Fragment": "F8",
        "Defect Type": "Infinite Recursion / Stack Overflow",
        "Minimal Failing Input": "n = 0 (or n = 2 for positive n)",
        "Cause": "Only checks n == 1; k(2) calls k(0), which bypasses 1 and recurses into negatives forever.",
        "Fix": "Add base cases: if n <= 0 return 0; if n == 1 return 1.",
        "Revised Complexity": "Θ(φⁿ)",
    },
    {
        "Fragment": "F5",
        "Defect Type": "Infinite Recursion on Negative Edge Case",
        "Minimal Failing Input": "n = -1",
        "Cause": "Base case only checks n == 0; negative inputs decrement forever.",
        "Fix": "Change base case from (n == 0) to (n <= 0).",
        "Revised Complexity": "Θ(2ⁿ)",
    },
]


if __name__ == "__main__":
    print("=== Task 4.2: Defect Audit Verification ===")
    print("\n1) Testing Buggy Versions (Safely):")
    print("  F7 (n=1):", f7_buggy_simulation(1))
    print("  F8 (n=2):", f8_buggy_simulation(2))
    print("  F5 (n=-1):", f5_buggy_simulation(-1))

    print("\n2) Testing Patched Versions:")
    print("  F7 Fixed (n=8) -> ops:", f7_fixed(8))
    print("  F8 Fixed (n=6) -> (val, calls):", f8_fixed(6))
    print("  F5 Fixed (n=-1) -> (val, calls):", f5_fixed(-1))
    print("  F5 Fixed (n=5) -> (val, calls):", f5_fixed(5))