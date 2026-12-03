"""
Day 5 - list comprehensions and nested lists
Date: 2026-12-03 (IST)

Exercise: a ward of three patients, three SpO2 readings each. Keep only the
readings below 94 for each patient, using one nested list comprehension.

Output:
[[91], [93, 88], []]
"""

ward = [[98, 95, 91], [97, 93, 88], [99, 96, 94]]
low = [[n for n in p if n < 94] for p in ward]
print(low)
