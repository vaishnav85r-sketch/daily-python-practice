"""
Day 19 - UML class and interaction diagrams + the Observer pattern
Date: 2026-12-21 (IST)

Exercise: a SpO2 monitoring system. One sensor, a nurse display that shows every
reading, and a low-SpO2 alarm that reacts only below 94. Both watchers must react
without the sensor knowing who they are. Part 1 is the UML class diagram; Part 2 is
the code below, with the alarm detached before the last reading.

Output:
NurseDisplay: SpO2 97

NurseDisplay: SpO2 92

Alarm: low SpO2 92

NurseDisplay: SpO2 89

Alarm: low SpO2 89

--- Alarm detached ---

NurseDisplay: SpO2 91

[97, 92, 89, 91]
"""


class Observer:
  def update(self, value):
    pass

class NurseDisplay(Observer):
  def update(self, value):
    print(f"NurseDisplay: SpO2 {value}")
    print()

class LowSpo2Alarm(Observer):
  def update(self, value):
    if value < 94:
      print(f"Alarm: low SpO2 {value}")
      print()

class Spo2Monitor:
  def __init__(self):
    self.readings = []
    self._observers = []
  def attach(self, obs):
    self._observers.append(obs)
  def detach(self, obs):
    self._observers.remove(obs)
  def set_reading(self, value):
    self.readings.append(value)
    for obs in self._observers:
      obs.update(value)

m = Spo2Monitor()
nurse = NurseDisplay()
alarm = LowSpo2Alarm()
m.attach(nurse)
m.attach(alarm)
for i in (97, 92, 89):
  m.set_reading(i)
print("--- Alarm detached ---")
print()
m.detach(alarm)
m.set_reading(91)
print(m.readings)
