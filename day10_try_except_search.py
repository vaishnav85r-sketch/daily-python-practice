"""
Day 10 - try / except and validation + linear search
Date: 2026-12-12 (IST)

Exercise:
A ward's SpO2 export is a list of strings and some entries are "NA".
1. clean_readings(raw) - returns a list of ints, skipping any value that is not a
   number with try / except instead of crashing, and counts the skips.
2. find_low(readings, limit) - a linear search returning the position of the first
   reading below the limit, or -1 if there is none.
Print the cleaned list, the skipped count, and find_low(cleaned, 94).

Output:
([96, 93, 88, 97], 2)
[96, 93, 88, 97]
2
1
"""

raw = ["96", "NA", "93", "88", "NA", "97"]
def clean_readings(raw):
  clean = []
  count = 0
  for value in raw:
    try:
      clean.append(int(value))
    except ValueError:
      count += 1
  return clean, count
cleaned, skipped = clean_readings(raw)
print(clean_readings(raw))
def find_low(readings, limit):
  for i, r in enumerate(readings):
    if  r < limit:
      return i
  return -1
print(cleaned)
print(skipped)
print(find_low(cleaned, 94))
