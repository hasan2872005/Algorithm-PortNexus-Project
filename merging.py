from Case_1.sorting import merge_sort


def merge_strategy_a(master, batch):
    """Strategy A: دمج المصفوفتين في الآخر وإعادة الترتيب بالكامل O((n+m)log(n+m))"""
    combined = list(master) + list(batch)
    # نرتب تصاعدياً هنا باستخدام دالة دمج تصاعدية لقياس المقارنات بدقة
    comparisons = 0

    def _merge_asc(left, right):
        nonlocal comparisons
        res = []
        i = j = 0
        while i < len(left) and j < len(right):
            comparisons += 1
            if left[i] <= right[j]:
                res.append(left[i])
                i += 1
            else:
                res.append(right[j])
                j += 1
        res.extend(left[i:])
        res.extend(right[j:])
        return res

    def _sort_asc(sub):
        if len(sub) <= 1:
            return sub
        mid = len(sub) // 2
        return _merge_asc(_sort_asc(sub[:mid]), _sort_asc(sub[mid:]))

    sorted_all = _sort_asc(combined)
    return sorted_all, comparisons, len(combined)


def merge_strategy_b(master, batch):
    """Strategy B: Two-Pointer Linear Merge في O(n + m)"""
    n, m = len(master), len(batch)
    merged = []
    i = j = 0
    comparisons = 0
    writes = 0

    while i < n and j < m:
        comparisons += 1
        if master[i] <= batch[j]:
            merged.append(master[i])
            i += 1
        else:
            merged.append(batch[j])
            j += 1
        writes += 1

    while i < n:
        merged.append(master[i])
        i += 1
        writes += 1

    while j < m:
        merged.append(batch[j])
        j += 1
        writes += 1

    return merged, comparisons, writes


def merge_strategy_c(master, batch):
    """Strategy C: Binary Search لإيجاد مكان كل عنصر + Shifting للإدراج O(m log n + m*n)"""
    arr = list(master)
    comparisons = 0
    shifts = 0

    for item in batch:
        # Binary Search لإيجاد أول موضع مناسب للإدراج
        low, high = 0, len(arr)
        while low < high:
            mid = low + (high - low) // 2
            comparisons += 1
            if arr[mid] <= item:
                low = mid + 1
            else:
                high = mid
        # عدد العناصر التي سيتم إزاحتها لليمين هو len(arr) - low
        shifts += (len(arr) - low)
        arr.insert(low, item)

    return arr, comparisons, shifts