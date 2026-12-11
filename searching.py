import random
import time
import math
import os
import matplotlib.pyplot as plt


def linear_search(arr, target):
    """بحث خطي - يعيد (index, comparisons)"""
    comparisons = 0
    for i, val in enumerate(arr):
        comparisons += 1
        if val == target:
            return i, comparisons
    return -1, comparisons


def iterative_binary_search(sorted_arr, target):
    """بحث ثنائي تكراري - يعيد (index, comparisons)"""
    low, high = 0, len(sorted_arr) - 1
    comparisons = 0
    while low <= high:
        mid = low + (high - low) // 2
        comparisons += 1
        if sorted_arr[mid] == target:
            return mid, comparisons
        comparisons += 1
        if target < sorted_arr[mid]:
            high = mid - 1
        else:
            low = mid + 1
    return -1, comparisons


def recursive_binary_search(sorted_arr, target):
    """
    بحث ثنائي عودي - يعيد (index, comparisons, stack_calls).
    ملاحظة: عداد stack_calls يشمل استدعاء حالة الأساس (Base Case: low > high) الذي يعيد -1.
    """
    comparisons = 0
    calls = 0

    def _search(low, high):
        nonlocal comparisons, calls
        calls += 1  # يشمل استدعاء الـ Base Case عند فشل البحث
        if low > high:
            return -1
        mid = low + (high - low) // 2
        comparisons += 1
        if sorted_arr[mid] == target:
            return mid
        comparisons += 1
        if target < sorted_arr[mid]:
            return _search(low, mid - 1)
        else:
            return _search(mid + 1, high)

    idx = _search(0, len(sorted_arr) - 1)
    return idx, comparisons, calls


def run_breakeven_experiment(n=50_000, save_plot_path="reports/plots/breakeven_q.png"):
    """حساب والتحقق التجريبي من نقطة التعادل q"""
    # حساب نظري لـ N = 10^6
    N_target = 1_000_000
    log_n = math.log2(N_target)
    # أسوأ حالة: N * log2(N) + q * log2(N) < q * N
    q_theoretical_worst = math.ceil((N_target * log_n) / (N_target - log_n))
    # الحالة المتوسطة: N * log2(N) + q * log2(N) < q * (N / 2)
    q_theoretical_avg = math.ceil((N_target * log_n) / ((N_target / 2) - log_n))

    # تجربة عملية على N = 50,000 لتنفيذ سريع ودقيق
    unsorted_data = random.sample(range(n * 10), n)
    q_values = [1, 5, 10, 20, 30, 40, 50, 75, 100]
    linear_times, sort_bin_times = [], []
    empirical_q = None

    for q in q_values:
        queries = [random.choice(unsorted_data) for _ in range(q)]

        # الطريقة 1: q عمليات Linear Search مباشرة بدون ترتيب
        t0 = time.perf_counter()
        for target in queries:
            linear_search(unsorted_data, target)
        t_lin = (time.perf_counter() - t0) * 1000

        # الطريقة 2: ترتيب مرة واحدة + q عمليات Binary Search
        t0 = time.perf_counter()
        sorted_copy = sorted(unsorted_data)
        for target in queries:
            iterative_binary_search(sorted_copy, target)
        t_sb = (time.perf_counter() - t0) * 1000

        linear_times.append(t_lin)
        sort_bin_times.append(t_sb)
        if empirical_q is None and t_sb < t_lin:
            empirical_q = q

    if save_plot_path:
        os.makedirs(os.path.dirname(save_plot_path), exist_ok=True)
        plt.figure(figsize=(8, 5))
        plt.plot(q_values, linear_times, marker='o', label='q Unsorted Linear Searches')
        plt.plot(q_values, sort_bin_times, marker='s', label='Sort Once + q Binary Searches')
        if empirical_q:
            plt.axvline(empirical_q, color='green', linestyle='--', label=f'Empirical Break-even q ≈ {empirical_q}')
        plt.title(f'Search Break-even Analysis (N = {n:,})')
        plt.xlabel('Number of Queries (q)')
        plt.ylabel('Total Time (ms)')
        plt.legend()
        plt.grid(True, alpha=0.3)
        plt.tight_layout()
        plt.savefig(save_plot_path, dpi=200)
        plt.close()

    return {
        "N_theoretical": N_target,
        "q_theoretical_worst_case": q_theoretical_worst,
        "q_theoretical_avg_case": q_theoretical_avg,
        "N_empirical": n,
        "q_values": q_values,
        "linear_times_ms": linear_times,
        "sort_binary_times_ms": sort_bin_times,
        "empirical_breakeven_q": empirical_q,
    }