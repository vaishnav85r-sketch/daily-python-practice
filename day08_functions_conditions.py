"""
Day 8 - if / elif / else + loops inside functions
Date: 2026-12-07 (IST)

Exercise:
A ward's temperatures (invented). Write fever_report(temps) returning a list of
strings for every reading 38.0 or above - 39.5 or above is "high fever", 38.0 to
39.4 is "fever", below 38.0 is not reported. Write first_high(temps) returning
only the first reading at 39.5 or above, using return inside the loop, and None
if there is none.

Output:
['38.6 ---> fever', '39.4 ---> fever', '38.1 ---> fever', '40.0 ---> high fever']
40.0
"""

temps = [37.2, 38.6, 39.4, 38.1, 40.0, 37.0]
def fever_report(temps):
  temp_readings = []
  for value in temps:
    if value >= 39.5:
      temp_readings.append(f"{value} ---> high fever")
    elif value >= 38.0:
      temp_readings.append(f"{value} ---> fever")
  return temp_readings
print(fever_report(temps))
#second function
def first_high(temps):
  for value in temps:
    if value >= 39.5:
      return value
  return None
print(first_high(temps))
