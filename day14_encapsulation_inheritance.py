"""
Day 14 - encapsulation (private attributes, getters and setters) + inheritance
Date: 2026-12-16 (IST)

Exercise: guard a vital reading behind a @property setter that rejects any value outside
the allowed range, then let the SpO2 and HeartRate subclasses supply their own limits
through low / high and super().__init__(). Print both objects and the heart-rate status,
then show that a rejected value never reaches the object.

Output:
Rejected --> SpO2: 55 outside 70 - 100
SpO2 = 96
HeartRate = 112
tachycardia
96
"""

class vital:
  low, high = 0, 250

  def __init__(self, name, value):
    self.name = name
    self.value = value


  @property
  def value(self):
    return self._value


  @value.setter
  def value(self, v):
    if v < self.low or v > self.high:
      raise ValueError(f"{self.name}: {v} outside {self.low} - {self.high}")
    self._value = v

  def __str__(self):
    return self.name + " = " + str(self.value)

class SpO2(vital):
  low, high = 70, 100

  def __init__(self, value):
    super().__init__("SpO2", value)

class HeartRate(vital):
  low, high = 30, 220

  def __init__(self, value):
    super().__init__("HeartRate", value)

  def __str__(self):
    return self.name + " = " + str(self.value)

  def status(self):
    if self.value > 100:
      return "tachycardia"
    elif self.value < 60:
      return "bradycardia"
    else:
      return "normal"

try:
    spo2 = SpO2(96)
    hr = HeartRate(112)
    spo2.value = 55
except ValueError as v:
    print("Rejected -->", v)

print(spo2)
print(hr)
print(hr.status())
print(spo2.value)
