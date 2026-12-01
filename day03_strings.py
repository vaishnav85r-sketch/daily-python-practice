"""
Day 3 - strings, slicing and split
Date: 2026-12-01 (IST)

Exercise: parse a vitals string "TEMP:38.6|HR:104|SpO2:94" with split and print
each label and value, then slice the systolic value out of "BP:120/80".

Output:
TEMP --> 38.6
HR --> 104
SpO2 --> 94
120
"""

reading = "TEMP:38.6|HR:104|SpO2:94"
for i in reading.split("|"):
  label, value = i.split(":")
  print(f"{label} --> {value}")

bp = "BP:120/80"
print(bp[3:6])
