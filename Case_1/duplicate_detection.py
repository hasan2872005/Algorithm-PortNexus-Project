import random
import time
import os
import matplotlib.pyplot as plt
from Case_1.sorting import merge_sort


def detect_duplicates_brute_force(records, key_func=None):
    """مقارنة كل عنصر بكل العناصر التي تليه O(N^2)"""
    n = len(records)
    comparisons = 0
    duplicates = set()
    for i in range(n - 1):
        val_i = key_func(records[i]) if key_func else records[i]
        for j in range(i + 1, n):
            comparisons += 1
            val_j = key_func(records[j]) if key_func else records[j]
            if val_i == val_j:
                duplicates.add(val_i)
    return list(duplicates), comparisons


def detect_duplicates_sort_then_scan(records, key_func=None):
    """ترتيب السجلات أولاً O(N log N) ثم مسح خطي O(N)"""
    sorted_records, sort_comps = merge_sort(records, key_func=key_func)
    scan_comps = 0
    duplicates = set()
    for i in range(len(sorted_records) - 1):
        scan_comps += 1
        val_curr = key_func(sorted_records[i]) if key_func else sorted_records[i]
        val_next = key_func(sorted_records[i + 1]) if key_func else sorted_records[i + 1]
        if val_curr == val_next:
            duplicates.add(val_curr)
    return list(duplicates), sort_comps + scan_comps


def run_crossover_experiment(save_plot_path="reports/plots/crossover_n0.png"):
    """تحديد نقطة التقاطع N0 عملياً ورسم المنحنى"""
    sizes = [5, 10, 15, 20, 30, 40, 50, 75, 100, 150, 200, 300, 500]
    bf_times, ss_times = [], []
    bf_comps_list, ss_comps_list = [], []
    n0_time = None
    n0_comps = None

    for n in sizes:
        # مصفوفة بدون تكرار لتمثيل أسوأ حالة
        data = [f"CONT_{i:06d}" for i in range(n)]
        random.shuffle(data)

        # قياس Brute Force (متوسط 20 تشغيل لدقة الوقت)
        t0 = time.perf_counter()
        for _ in range(20):
            _, bf_c = detect_duplicates_brute_force(data)
        t_bf = (time.perf_counter() - t0) / 20 * 1000  # بالمللي ثانية

        # قياس Sort-then-Scan
        t0 = time.perf_counter()
        for _ in range(20):
            _, ss_c = detect_duplicates_sort_then_scan(data)
        t_ss = (time.perf_counter() - t0) / 20 * 1000

        bf_times.append(t_bf)
        ss_times.append(t_ss)
        bf_comps_list.append(bf_c)
        ss_comps_list.append(ss_c)

        if n0_comps is None and ss_c < bf_c:
            n0_comps = n
        if n0_time is None and t_ss < t_bf:
            n0_time = n

    if save_plot_path:
        os.makedirs(os.path.dirname(save_plot_path), exist_ok=True)
        plt.figure(figsize=(8, 5))
        plt.plot(sizes, bf_times, marker='o', label='Brute Force O(N²)')
        plt.plot(sizes, ss_times, marker='s', label='Sort-then-Scan O(N log N)')
        if n0_time:
            plt.axvline(n0_time, color='red', linestyle='--', label=f'Crossover N0 ≈ {n0_time}')
        plt.title('Duplicate Detection: Brute Force vs Sort-then-Scan')
        plt.xlabel('Batch Size (N)')
        plt.ylabel('Execution Time (ms)')
        plt.legend()
        plt.grid(True, alpha=0.3)
        plt.tight_layout()
        plt.savefig(save_plot_path, dpi=200)
        plt.close()

    return {
        "sizes": sizes,
        "bf_times_ms": bf_times,
        "ss_times_ms": ss_times,
        "bf_comparisons": bf_comps_list,
        "ss_comparisons": ss_comps_list,
        "crossover_n0_time": n0_time,
        "crossover_n0_comparisons": n0_comps,
    }