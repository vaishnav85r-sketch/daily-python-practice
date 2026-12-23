"""
Day 20 - Command pattern: interface, receiver, concrete command, invoker
Date: 2026-12-23 (IST)

Exercise: Write a program with three classes - InfusionPump with start()
printing "Ward-3: infusion started", StartPumpCommand holding the pump with
execute() calling the pump's start(), and NurseStation with press(command)
calling command.execute(). Create one pump, one station, press one command.

Output:
Ward-3: infusion started
"""

class command:
  def execute(self):
    pass

class InfusionPump:
  def __init__(self, ward):
    self.ward = ward
  def start(self):
    print(f"{self.ward}: infusion started")


class StartPumpCommand(command):
  def __init__(self, pump):
   self.pump = pump
  def execute(self):
   self.pump.start()

class NurseStation:
  def press(self, command):
    command.execute()

pump = InfusionPump("Ward-3")
station = NurseStation()
station.press(StartPumpCommand(pump))
