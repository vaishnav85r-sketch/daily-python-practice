"""
Day 1 - f-strings and format specs
Date: 2026-11-29 (IST)

Exercise: print one patient vitals line with an f-string, using a format spec
({temp:.1f}) to fix the temperature to one decimal place.

Output:
Patient A | HR 112 bpm | Temp 38.6 C | SpO2 91%
"""

patient_name = "Patient A"
hr = 112
temp = 38.56
spo2 = 91
print(f"{patient_name} | HR {hr} bpm | Temp {temp:.1f} C | SpO2 {spo2}%")
