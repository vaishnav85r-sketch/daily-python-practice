"""
Day 16 - numpy I + II: arrays, shape, dtype, slicing, vectorised maths, masks
Date: 2026-12-18 (IST)

Exercise: a wearable monitor logs SpO2 for 3 patients, 4 hourly readings each.
Build one 2-D array, print its shape and dtype, slice out patient 2's row and
the third reading of every patient, convert the whole array to a fraction of 1
rounded to 2 decimals with no loop, then build a mask for readings below 94,
print the mask, print the values it keeps, and count them.

Output:
Shape: (3, 4)
dtype: int64
patient 2: [99 97 95 93]
reading 3: [91 95 96]
Fraction: [[0.96 0.94 0.91 0.98]
 [0.99 0.97 0.95 0.93]
 [0.92 0.88 0.96 0.94]]
Mask: [[False False  True False]
 [False False False  True]
 [ True  True False False]]
Masked values: [91 93 92 88]
Mask size:  4
"""

import numpy as np
spo2 = np.array([[96, 94, 91, 98],
                [99, 97, 95, 93],
                [92, 88, 96, 94]])
print("Shape:", spo2.shape)
print("dtype:", spo2.dtype)
print("patient 2:", spo2[1])
print("reading 3:", spo2[:,2])
print("Fraction:",np.round(spo2 / 100, 2))
mask = spo2 < 94
print("Mask:", mask)
print("Masked values:", spo2[mask])
print("Mask size: ", spo2[mask].size)

# Fixed: rows needed one outer bracket, patient 2 is index 1, the third reading
# of every patient is a column (spo2[:, 2]), round() does not work on arrays so
# np.round is used, the mask is the comparison alone, and the count is
# spo2[mask].size because mask.size would count all 12 readings.
