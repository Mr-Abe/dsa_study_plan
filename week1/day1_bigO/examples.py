#!/usr/bin/env python3
"""
Big-O Examples — Week 1 / Day 1

Run this file to see example outputs.
"""

from bisect import bisect_left


def constant_time_lookup(items):
    """O(1): Return first item if any."""
    return items[0] if items else None


def linear_search(items, target):
    """O(n): Return index of target or -1."""
    for i, x in enumerate(items):
        if x == target:
            return i
    return -1


def quadratic_pairs(items):
    """O(n^2): Count pairs (i, j) with i < j."""
    count = 0
    for i in range(len(items)):
        for j in range(i + 1, len(items)):
            count += 1
    return count


def log_time_binary_search(sorted_items, target):
    """O(log n): Binary search using bisect."""
    i = bisect_left(sorted_items, target)
    if i != len(sorted_items) and sorted_items[i] == target:
        return i
    return -1


if __name__ == "__main__":
    data = [1, 3, 5, 7, 9]
    print("O(1):", constant_time_lookup(data))
    print("O(n) linear search for 7:", linear_search(data, 7))
    print("O(n^2) pairs in len=5:", quadratic_pairs(data))
    print("O(log n) binary search for 5:", log_time_binary_search(data, 5))

