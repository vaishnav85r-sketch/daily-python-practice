"""
Day 17 - pandas I + II: DataFrame, head/shape, boolean filtering, groupby, missing data
Date: 2026-12-19 (IST)

Exercise: build a ward vitals table of 8 patients across two wards, with two
SpO2 cells left blank. Print the first 3 rows and the shape, print only the
rows where SpO2 is below 95 with patient/ward/SpO2, count the missing cells,
fill the blank SpO2 with the column mean rounded to 2 decimals, and print the
mean HR per ward with groupby.

Output:
  Patient Ward  hr  SpO2
0      P1    A  92  95.0
1      P2    A  84  84.0
2      P3    B  96  93.0
(8, 4)
SpO2 below 95:   Patient Ward  SpO2
1      P2    A  84.0
2      P3    B  93.0
3      P4    A  88.0
5      P6    B  78.0
Missing cells: 2
Filled values: 0    95.0
1    84.0
2    93.0
3    88.0
4    89.5
5    78.0
6    99.0
7    89.5
Name: SpO2, dtype: float64
Mean HR per ward: Ward
A    92.400000
B    93.333333
Name: hr, dtype: float64
"""

import pandas as pd
vitals = pd.DataFrame({
      "Patient" : ["P1", "P2", "P3", "P4", "P5", "P6", "P7", "P8"],
      "Ward" : ["A", "A", "B", "A", "A", "B", "A", "B"],
      "hr" : [ 92, 84, 96, 99, 90, 89, 97, 95],
      "SpO2" : [ 95, 84, 93, 88, None, 78, 99, None]
})
print(vitals.head(3))
print(vitals.shape)
mask = vitals["SpO2"] < 95
print("SpO2 below 95:", vitals[mask] [["Patient", "Ward", "SpO2"]])
print("Missing cells:", vitals.isnull().sum().sum())
print("Filled values:", vitals["SpO2"].fillna(vitals["SpO2"].mean()).round(2))
print("Mean HR per ward:", vitals.groupby("Ward")["hr"].mean())

# Fixed: the filter went through three wrong shapes before it worked -
# vitals["SpO2" < "95"] compared the column name with a string and gave
# KeyError: False, vitals["SpO2" < 95] gave TypeError (str vs int), and
# vitals["SpO2"] < 95[[...]] gave TypeError ('int' object is not
# subscriptable). The mask is its own line now: vitals[mask][["cols"]].
