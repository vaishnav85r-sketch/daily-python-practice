"""
Day 12 - binary search + recursion I (base case, call stack)
Date: 2026-12-14 (IST)

Exercise: a district hospital lab keeps its sample IDs sorted. Write
find_sample(ids, target), an iterative binary search returning the index or -1,
and halvings(n), a recursive count of how many times n can be halved before it
reaches 1. Then print the index of 1178, the search for 1050, and halvings of
the list length.

Output:
12
-1
4
"""

sample_ids = [1002, 1015, 1033, 1048, 1061, 1077, 1090, 1104, 1119, 1130, 1145, 1160, 1178, 1190, 1205, 1219]

def find_sample(ids, target):
  low, high = 0, len(ids) - 1
  while low <= high:
    mid = (low + high) // 2
    if ids[mid] == target:
      return mid
    elif ids[mid] < target:
      low = mid + 1

    else:
      high = mid - 1

  return -1

def halvings(n):
  if n <= 1:
    return 0
  return 1 + halvings(n // 2)

print(find_sample(sample_ids, 1178))
print(find_sample(sample_ids, 1050))
print(halvings(len(sample_ids)))

# Fixed: the first version had `return mid` inside both the elif and else
# branches, so it returned 7 for both searches (mid after the first pass)
# instead of moving low/high and letting the while loop continue.
