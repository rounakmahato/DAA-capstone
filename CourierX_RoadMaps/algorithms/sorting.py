"""Sorting implementations for courier parcel prioritization."""
from typing import Callable, TypeVar
T = TypeVar("T")

def merge_sort(items: list[T], key: Callable[[T], object]) -> list[T]:
    """Stable O(n log n) merge sort; returns a new list."""
    if len(items) <= 1:
        return items.copy()
    mid = len(items) // 2
    left = merge_sort(items[:mid], key)
    right = merge_sort(items[mid:], key)
    out, i, j = [], 0, 0
    while i < len(left) and j < len(right):
        if key(left[i]) <= key(right[j]):
            out.append(left[i]); i += 1
        else:
            out.append(right[j]); j += 1
    out.extend(left[i:]); out.extend(right[j:])
    return out

def insertion_sort(items: list[T], key: Callable[[T], object]) -> list[T]:
    """Stable insertion sort; O(n^2) worst case, O(n) best case."""
    out = items.copy()
    for i in range(1, len(out)):
        item = out[i]
        j = i - 1
        while j >= 0 and key(out[j]) > key(item):
            out[j + 1] = out[j]
            j -= 1
        out[j + 1] = item
    return out
