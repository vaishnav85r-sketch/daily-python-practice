"""
Day 4 - lists
Date: 2026-12-01 (IST)

Exercise: store a patient's hourly SpO2 readings in a list, print how many
readings there are, append a new reading, and print the last value.

Output:
5
93
[97, 96, 95, 94, 96, 93]
"""

spo2 = [97, 96, 95, 94, 96]
print(len(spo2))
spo2.append(93)
print(spo2[-1])
print(spo2)
