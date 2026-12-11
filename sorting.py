import random
import time

def _get_key(item, key_func):
    return key_func(item) if key_func else item


def insertion_sort(arr, key_func=None):
    """ترتيب تنازلي (من الأعلى للأقل) مع عد المقارنات الفعلي"""
    data = list(arr)
    comparisons = 0
    n = len(data)
    for i in range(1, n):
        current = data[i]
        curr_val = _get_key(current, key_func)
        j = i - 1
        while j >= 0:
            comparisons += 1
            if _get_key(data[j], key_func) < curr_val:
                data[j + 1] = data[j]
                j -= 1
            else:
                break
        data[j + 1] = current
    return data, comparisons


def selection_sort(arr, key_func=None):
    """ترتيب تنازلي مع عد المقارنات الفعلي (دائماً n(n-1)/2)"""
    data = list(arr)
    comparisons = 0
    n = len(data)
    for i in range(n - 1):
        max_idx = i
        max_val = _get_key(data[max_idx], key_func)
        for j in range(i + 1, n):
            comparisons += 1
            val_j = _get_key(data[j], key_func)
            if val_j > max_val:
                max_idx = j
                max_val = val_j
        if max_idx != i:
            data[i], data[max_idx] = data[max_idx], data[i]
    return data, comparisons


def merge_sort(arr, key_func=None):
    """ترتيب تنازلي بـ Divide & Conquer مع عد المقارنات في خطوة الدمج"""
    comparisons = 0

    def _merge(left, right):
        nonlocal comparisons
        merged = []
        i = j = 0
        while i < len(left) and j < len(right):
            comparisons += 1
            if _get_key(left[i], key_func) >= _get_key(right[j], key_func):
                merged.append(left[i])
                i += 1
            else:
                merged.append(right[j])
                j += 1
        merged.extend(left[i:])
        merged.extend(right[j:])
        return merged

    def _sort(sub):
        if len(sub) <= 1:
            return sub
        mid = len(sub) // 2
        return _merge(_sort(sub[:mid]), _sort(sub[mid:]))

    result = _sort(list(arr))
    return result, comparisons


def quick_sort_median3(arr, key_func=None):
    """Quick Sort تنازلي بقاعدة Median-of-Three لاختيار الـ Pivot"""
    data = list(arr)
    comparisons = 0

    def _median_of_three(low, high):
        nonlocal comparisons
        mid = (low + high) // 2
        # ترتيب أول ووسط وآخر عنصر تنازلياً: data[low] >= data[mid] >= data[high]
        comparisons += 1
        if _get_key(data[low], key_func) < _get_key(data[mid], key_func):
            data[low], data[mid] = data[mid], data[low]
        comparisons += 1
        if _get_key(data[low], key_func) < _get_key(data[high], key_func):
            data[low], data[high] = data[high], data[low]
        comparisons += 1
        if _get_key(data[mid], key_func) < _get_key(data[high], key_func):
            data[mid], data[high] = data[high], data[mid]
        # وضع الـ Pivot في high - 1
        data[mid], data[high - 1] = data[high - 1], data[mid]
        return _get_key(data[high - 1], key_func)

    def _quicksort(low, high):
        nonlocal comparisons
        size = high - low + 1
        if size <= 1:
            return
        if size == 2:
            comparisons += 1
            if _get_key(data[low], key_func) < _get_key(data[high], key_func):
                data[low], data[high] = data[high], data[low]
            return

        pivot_val = _median_of_three(low, high)
        i = low
        j = high - 1
        while True:
            i += 1
            while i < high - 1:
                comparisons += 1
                if _get_key(data[i], key_func) > pivot_val:
                    i += 1
                else:
                    break
            j -= 1
            while j > low:
                comparisons += 1
                if _get_key(data[j], key_func) < pivot_val:
                    j -= 1
                else:
                    break
            if i >= j:
                break
            data[i], data[j] = data[j], data[i]

        data[i], data[high - 1] = data[high - 1], data[i]
        _quicksort(low, i - 1)
        _quicksort(i + 1, high)

    if len(data) > 1:
        _quicksort(0, len(data) - 1)
    return data, comparisons


def adaptive_hybrid_sort(arr, key_func=None, threshold=16):
    """
    خوارزمية هجينة ذكية للبيانات شبه المترتبة (Nearly-sorted):
    1) فحص خطي سريع O(n): لو المصفوفة مترتبة بالفعل نخرج فوراً.
    2) استخدام Merge Sort للأجزاء الكبيرة، والتبديل إلى Insertion Sort لما الحجم <= threshold.
    """
    data = list(arr)
    n = len(data)
    if n <= 1:
        return data, 0

    comparisons = 0
    # فحص سريع هل البيانات مترتبة تنازلياً بالفعل؟
    is_sorted = True
    for i in range(n - 1):
        comparisons += 1
        if _get_key(data[i], key_func) < _get_key(data[i + 1], key_func):
            is_sorted = False
            break
    if is_sorted:
        return data, comparisons

    def _insertion_sub(sub):
        nonlocal comparisons
        for i in range(1, len(sub)):
            curr = sub[i]
            curr_val = _get_key(curr, key_func)
            j = i - 1
            while j >= 0:
                comparisons += 1
                if _get_key(sub[j], key_func) < curr_val:
                    sub[j + 1] = sub[j]
                    j -= 1
                else:
                    break
            sub[j + 1] = curr
        return sub

    def _merge(left, right):
        nonlocal comparisons
        merged = []
        i = j = 0
        while i < len(left) and j < len(right):
            comparisons += 1
            if _get_key(left[i], key_func) >= _get_key(right[j], key_func):
                merged.append(left[i])
                i += 1
            else:
                merged.append(right[j])
                j += 1
        merged.extend(left[i:])
        merged.extend(right[j:])
        return merged

    def _hybrid(sub):
        if len(sub) <= threshold:
            return _insertion_sub(sub)
        mid = len(sub) // 2
        return _merge(_hybrid(sub[:mid]), _hybrid(sub[mid:]))

    return _hybrid(data), comparisons