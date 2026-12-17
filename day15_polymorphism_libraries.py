"""
Day 15 - polymorphism + standard libraries (math, statistics)
Date: 2026-12-17 (IST)

Exercise: a LabTest base class with flag(); Glucose and Potassium subclasses
override flag() with their own thresholds and fall back to super().flag().
Six objects go into one list and one loop prints them all, no isinstance
checks. Then the three glucose values are summarised with statistics.mean
rounded to 1 decimal, and math.ceil of that mean.

Output:
Glucose: 150 - HIGH
Potassium: 4 - normal
Glucose: 120 - normal
Potassium: 2 - LOW
Glucose: 100 - normal
Potassium: 5 - normal
Mean of Glucose: 123.3
rounded: 124
"""

import statistics
import math
class LabTest:
  def __init__(self, name, value):
    self.name = name
    self.value = value
  def flag(self):
    return f"{self.name}: {self.value} - normal"
class Glucose(LabTest):
  def flag(self):
    if self.value > 140:
      return f"{self.name}: {self.value} - HIGH"
    return super().flag()
class Potassium(LabTest):
  def flag(self):
    if self.value < 3.5:
      return f"{self.name}: {self.value} - LOW"
    return super().flag()
list = [Glucose("Glucose", 150), Potassium("Potassium",4), Glucose("Glucose", 120), Potassium("Potassium",2), Glucose("Glucose", 100), Potassium("Potassium",5)]
for r in list:
  print(r.flag())
Glucose = [150, 120, 100]
m = round(statistics.mean(Glucose),1)
print("Mean of Glucose:", m)
print("rounded:", math.ceil(m))

# Fixed: super.flag() -> super().flag() in both subclasses, and def Flag -> def flag in Potassium
