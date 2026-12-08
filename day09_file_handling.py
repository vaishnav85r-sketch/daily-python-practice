"""
Day 9 - file handling I + II: open, read, write, append
Date: 2026-12-08 (IST)

Exercise: write four invented heart-rate readings to a text file, read them
back, write only the readings above 100 into a new file, then count them by
reading that new file back off disk.

Output:
2
[['patient_1', '72'], ['patient_2', '118'], ['patient_3', '64'], ['patient_4', '101']]
"""

with open("hr_readings.txt", "w") as f:
  f.write("patient_1,72\npatient_2,118\npatient_3,64\npatient_4,101\n")
with open("hr_readings.txt", "r") as f:
  rows = [line.strip().split(",") for line in f]
with open("flagged_hr.txt", "w") as f:
  for row,hr in rows:
    if int(hr) > 100:
      f.write(f"{row}, {hr}\n")
with open("flagged_hr.txt", "r") as f:
  rows2 = [line.strip().split(",") for line in f]
print(len(rows2))
print(rows)

# Fixed: the readings were first written wrapped in apostrophes ('72'), so the
# field read back was "'72'" and int() raised ValueError. Removing the quotes
# from the data line was the whole fix.
