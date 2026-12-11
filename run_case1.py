import os
import sys
import random
import math

# السطر ده بيضمن إن بايثون يشوف فولدر Case_1 من أي مكان من غير أخطاء
sys.path.insert(0, os.path.abspath(os.path.dirname(__file__)))

from Case_1.sorting import (
    insertion_sort,
    selection_sort,
    merge_sort,
    quick_sort_median3,
    adaptive_hybrid_sort,
)
from Case_1.duplicate_detection import run_crossover_experiment
from Case_1.searching import (
    linear_search,
    iterative_binary_search,
    recursive_binary_search,
    run_breakeven_experiment,
)
from Case_1.merging import merge_strategy_a, merge_strategy_b, merge_strategy_c


def main():
    print("=" * 55)
    print("1) تشغيل Task 1.1: مقارنة خوارزميات الترتيب (N = 20)")
    print("=" * 55)
    sample_vessels = [random.randint(10, 500) for _ in range(20)]
    for name, func in [
        ("Insertion Sort", insertion_sort),
        ("Selection Sort", selection_sort),
        ("Merge Sort", merge_sort),
        ("Quick Sort (Median-of-3)", quick_sort_median3),
        ("Adaptive Hybrid Sort", adaptive_hybrid_sort),
    ]:
        _, comps = func(sample_vessels)
        print(f"{name:<26} -> Comparisons: {comps}")

    # اختبار البيانات شبه المترتبة (Nearly-sorted)
    nearly_sorted = sorted(sample_vessels, reverse=True)
    nearly_sorted[0], nearly_sorted[1] = nearly_sorted[1], nearly_sorted[0]
    _, comps_nearly = adaptive_hybrid_sort(nearly_sorted)
    print(f"Adaptive on Nearly-Sorted  -> Comparisons: {comps_nearly}")

    print("\n" + "=" * 55)
    print("2) تشغيل Task 1.2: تجربة نقطة التقاطع N0 ورسم الصورة...")
    print("=" * 55)
    res_12 = run_crossover_experiment("reports/plots/crossover_n0.png")
    print(f"نقطة التقاطع في عدد المقارنات N0 = {res_12['crossover_n0_comparisons']}")
    print(f"نقطة التقاطع في الوقت الفعلي N0  = {res_12['crossover_n0_time']}")
    print("تم حفظ الصورة في: reports/plots/crossover_n0.png")

    print("\n" + "=" * 55)
    print("3) تشغيل Task 1.3: مقارنة البحث + نقطة التعادل q ورسم الصورة...")
    print("=" * 55)
    sorted_ids = list(range(1000))
    _, c_lin = linear_search(sorted_ids, -5)  # أسوأ حالة (غير موجود)
    _, c_iter = iterative_binary_search(sorted_ids, -5)
    _, c_rec, calls_rec = recursive_binary_search(sorted_ids, -5)
    print(f"أسوأ حالة على N=1000 (عنصر غير موجود):")
    print(f"  Linear Search           -> Comparisons: {c_lin}")
    print(f"  Iterative Binary Search -> Comparisons: {c_iter}")
    print(f"  Recursive Binary Search -> Comparisons: {c_rec}, Stack Calls: {calls_rec}")

    res_13 = run_breakeven_experiment(n=50_000, save_plot_path="reports/plots/breakeven_q.png")
    print(f"نقطة التعادل النظرية (N=10^6) Worst-Case q = {res_13['q_theoretical_worst_case']}")
    print(f"نقطة التعادل العملية على جهازك (N=50,000) q = {res_13['empirical_breakeven_q']}")
    print("تم حفظ الصورة في: reports/plots/breakeven_q.png")

    print("\n" + "=" * 55)
    print("4) تشغيل Task 1.4: مقارنة استراتيجيات الدمج (n = 10,000)")
    print("=" * 55)
    n = 10_000
    master = sorted(random.sample(range(n * 10), n))
    for label, m in [("m = 5", 5), ("m = sqrt(n) = 100", int(math.sqrt(n))), ("m = n = 10000", n)]:
        batch = sorted(random.sample(range(n * 10), m))
        _, ca, _ = merge_strategy_a(master, batch)
        _, cb, _ = merge_strategy_b(master, batch)
        _, cc, shifts = merge_strategy_c(master, batch)
        print(f"\nالحالة [{label}]:")
        print(f"  Strategy A (Re-sort)      -> Comparisons: {ca}")
        print(f"  Strategy B (Two-Pointer)  -> Comparisons: {cb}")
        print(f"  Strategy C (Binary+Shift) -> Comparisons: {cc}, Shifts: {shifts}")


if __name__ == "__main__":
    main()