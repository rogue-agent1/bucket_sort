#!/usr/bin/env python3
"""Bucket sort — distribution sort for uniform data."""
import sys, random
def bucket_sort(arr, num_buckets=10):
    if not arr: return arr
    lo, hi = min(arr), max(arr); rng = hi - lo + 1
    buckets = [[] for _ in range(num_buckets)]
    for x in arr: buckets[min(num_buckets-1, int((x-lo)/rng * num_buckets))].append(x)
    for b in buckets: b.sort()
    return [x for b in buckets for x in b]
if __name__ == "__main__":
    n = int(sys.argv[1]) if len(sys.argv) > 1 else 30
    arr = [random.uniform(0, 100) for _ in range(n)]
    result = bucket_sort(arr)
    print(f"Sorted {n} floats: {[round(x,1) for x in result[:15]]}...")
