"""
Day 11 - pseudocode, algorithm cost (counting comparisons, O(n^2)) + bubble sort
Date: 2026-12-13 (IST)

Exercise: Patient A's respiratory-rate readings, [22, 18, 25, 16, 20, 19].
Write the pseudocode first, then bubble-sort them from highest to lowest while
counting every comparison, and check the count against a hand prediction.

Output:
sorted: [25, 22, 20, 19, 18, 16]
count: 15
"""

#pseudocode:
# compares the numbers set the highest first
# if:
#   the smaller value goes next to bigger value
# shows the list and comparisons
def bubble_sort_desc(values):

  count = 0

  for i in range(len(values) - 1, 0, -1):
    for j in range(i):
      count += 1

      if values[j] < values[j+1]:



        temp = values[j]
        values[j] = values[j+1]
        values[j+1] = temp
  return values, count





Patient_A = [22, 18, 25, 16, 20, 19]
sorted_list, count = bubble_sort_desc(Patient_A)
print("sorted:", sorted_list)
print("count:" , count)
