"""
Case 4 - Task 4.1: Asymptotic & Recurrence Analysis
Implements fragments F1-F9 with basic operation counters to verify
their theoretical tight Theta running-time complexities.
"""

# ---------------------------------------------------------
# F1
# ---------------------------------------------------------
def f1(n: int) -> int:
    ops = 0
    for i in range(1, n + 1):
        for j in range(1, i + 1):
            ops += 1  # work()
    return ops


# ---------------------------------------------------------
# F2
# ---------------------------------------------------------
def f2(n: int) -> int:
    ops = 0
    i = n
    while i >= 1:
        for j in range(1, i + 1):
            ops += 1  # work()
        i = i // 2 
    return ops


# ---------------------------------------------------------
# F3
# ---------------------------------------------------------
def f3(n: int) -> int:
    ops = 0
    i = 1
    while i <= n:
        for j in range(1, n + 1):
            ops += 1  # work()
        i = i * 2
    return ops


# ---------------------------------------------------------
# F4
# ---------------------------------------------------------
def f4(n: int) -> int:
    ops = 0

    def helper(x: int) -> int:
        nonlocal ops
        if x <= 1:
            return 1
        for _ in range(1, x + 1):
            ops += 1  # work()
        return helper(x // 2) + helper(x // 2)

    helper(n)
    return ops


# ---------------------------------------------------------
# F5
# ---------------------------------------------------------
def f5(n: int) -> int:
    calls = 0

    def helper(x: int) -> int:
        nonlocal calls
        calls += 1
        if x <= 0:
            return 0
        return helper(x - 1) + helper(x - 1)

    helper(n)
    return calls


# ---------------------------------------------------------
# F6
# ---------------------------------------------------------
def f6(n: int) -> int:
    ops = 0

    def helper(x: int) -> int:
        nonlocal ops
        if x <= 1:
            return 1
        for _ in range(1, x * x + 1):
            ops += 1  # work()
        return helper(x // 3)

    helper(n)
    return ops


# ---------------------------------------------------------
# F7
# ---------------------------------------------------------
def f7_assuming_termination(n: int) -> int:
    ops = 0
    for i in range(1, n + 1):
        j = n
        while j >= 1:
            ops += 1  # work()
            j = j // 2
    return ops


# ---------------------------------------------------------
# F8
# ---------------------------------------------------------
def f8_assuming_termination(n: int) -> int:
    calls = 0

    def helper(x: int) -> int:
        nonlocal calls
        calls += 1
        if x <= 1:
            return 1
        return helper(x - 1) + helper(x - 2)

    helper(n)
    return calls


# ---------------------------------------------------------
# F9
# ---------------------------------------------------------
def f9(n: int) -> int:
    ops = 0
    for i in range(1, n + 1):
        ops += 1  # work()
    for i in range(1, n + 1):
        for j in range(1, n + 1):
            ops += 1  # work()
    return ops


# ---------------------------------------------------------
# Summary Metadata
# ---------------------------------------------------------
COMPLEXITY_SUMMARY = [
    {"Fragment": "F1", "Type": "Iterative", "Basic Op": "work()", "Recurrence": "N/A", "Tight Theta": "Θ(n²)"},
    {"Fragment": "F2", "Type": "Iterative", "Basic Op": "work()", "Recurrence": "N/A", "Tight Theta": "Θ(n)"},
    {"Fragment": "F3", "Type": "Iterative", "Basic Op": "work()", "Recurrence": "N/A", "Tight Theta": "Θ(n log n)"},
    {"Fragment": "F4", "Type": "Recursive", "Basic Op": "work()", "Recurrence": "T(n) = 2T(n/2) + Θ(n)", "Tight Theta": "Θ(n log n)"},
    {"Fragment": "F5", "Type": "Recursive", "Basic Op": "recursive call", "Recurrence": "T(n) = 2T(n-1) + Θ(1)", "Tight Theta": "Θ(2ⁿ)"},
    {"Fragment": "F6", "Type": "Recursive", "Basic Op": "work()", "Recurrence": "T(n) = T(n/3) + Θ(n²)", "Tight Theta": "Θ(n²)"},
    {"Fragment": "F7*", "Type": "Iterative", "Basic Op": "work()", "Recurrence": "N/A", "Tight Theta": "Θ(n log n)"},
    {"Fragment": "F8*", "Type": "Recursive", "Basic Op": "recursive call", "Recurrence": "T(n) = T(n-1) + T(n-2) + Θ(1)", "Tight Theta": "Θ(φⁿ)"},
    {"Fragment": "F9", "Type": "Iterative", "Basic Op": "work()", "Recurrence": "N/A", "Tight Theta": "Θ(n²)"},
]


def run_empirical_counts(n_small: int = 10) -> dict:
    """Runs all 9 fragments for a given n and returns their operation counts."""
    return {
        "F1": f1(n_small),
        "F2": f2(n_small),
        "F3": f3(n_small),
        "F4": f4(n_small),
        "F5": f5(n_small),
        "F6": f6(n_small),
        "F7*": f7_assuming_termination(n_small),
        "F8*": f8_assuming_termination(n_small),
        "F9": f9(n_small),
    }


if __name__ == "__main__":
    print("=== Task 4.1: Empirical Operation Counts ===")
    for n in [4, 8, 12]:
        counts = run_empirical_counts(n)
        print(f"\nFor n = {n}:")
        for frag, count in counts.items():
            print(f"  {frag:4s} -> {count} ops")