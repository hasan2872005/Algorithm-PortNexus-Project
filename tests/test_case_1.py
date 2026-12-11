import os
import sys
import unittest

# لضمان رؤية فولدر المشروع الرئيسي PortNexus
ROOT_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
if ROOT_DIR not in sys.path:
    sys.path.insert(0, ROOT_DIR)

from Case_1.sorting import (
    insertion_sort,
    selection_sort,
    merge_sort,
    quick_sort_median3,
    adaptive_hybrid_sort,
)
from Case_1.duplicate_detection import (
    detect_duplicates_brute_force,
    detect_duplicates_sort_then_scan,
)
from Case_1.searching import (
    linear_search,
    iterative_binary_search,
    recursive_binary_search,
)
from Case_1.merging import (
    merge_strategy_a,
    merge_strategy_b,
    merge_strategy_c,
)


class TestCase1Algorithms(unittest.TestCase):
    def test_sorting_descending(self):
        arr = [12, 45, 7, 89, 34, 89, 2, 50]
        expected = sorted(arr, reverse=True)
        for func in [insertion_sort, selection_sort, merge_sort, quick_sort_median3, adaptive_hybrid_sort]:
            res, comps = func(arr)
            self.assertEqual(res, expected)
            self.assertGreater(comps, 0)

        # التأكد من أن Selection Sort يقوم دائماً بـ n(n-1)/2 مقارنة
        _, sel_comps = selection_sort(arr)
        n = len(arr)
        self.assertEqual(sel_comps, n * (n - 1) // 2)

    def test_duplicate_detection(self):
        records = ["BIC01", "BIC02", "BIC03", "BIC01", "BIC04", "BIC03"]
        dup_bf, _ = detect_duplicates_brute_force(records)
        dup_ss, _ = detect_duplicates_sort_then_scan(records)
        self.assertEqual(set(dup_bf), {"BIC01", "BIC03"})
        self.assertEqual(set(dup_ss), {"BIC01", "BIC03"})

        # أسوأ حالة بدون تكرار
        unique = ["A", "B", "C", "D", "E"]
        _, worst_comps = detect_duplicates_brute_force(unique)
        self.assertEqual(worst_comps, 5 * 4 // 2)

    def test_searching(self):
        sorted_arr = [10, 20, 30, 40, 50, 60, 70]
        # عنصر موجود
        self.assertEqual(linear_search(sorted_arr, 50)[0], 4)
        self.assertEqual(iterative_binary_search(sorted_arr, 50)[0], 4)
        idx_rec, _, calls_rec = recursive_binary_search(sorted_arr, 50)
        self.assertEqual(idx_rec, 4)
        self.assertGreaterEqual(calls_rec, 1)

        # عنصر غير موجود (التحقق من احتساب استدعاء Base Case)
        self.assertEqual(linear_search(sorted_arr, 99)[0], -1)
        self.assertEqual(iterative_binary_search(sorted_arr, 99)[0], -1)
        idx_nf, _, calls_nf = recursive_binary_search(sorted_arr, 99)
        self.assertEqual(idx_nf, -1)
        self.assertEqual(calls_nf, 4)  # 3 تقسيمات + 1 استدعاء Base Case

    def test_merging_strategies(self):
        master = [2, 5, 8, 12, 20]
        batch = [1, 6, 15]
        expected = [1, 2, 5, 6, 8, 12, 15, 20]

        res_a, _, _ = merge_strategy_a(master, batch)
        res_b, comps_b, _ = merge_strategy_b(master, batch)
        res_c, _, _ = merge_strategy_c(master, batch)

        self.assertEqual(res_a, expected)
        self.assertEqual(res_b, expected)
        self.assertEqual(res_c, expected)
        self.assertGreaterEqual(comps_b, min(len(master), len(batch)))
        self.assertLessEqual(comps_b, len(master) + len(batch) - 1)


if __name__ == "__main__":
    unittest.main()