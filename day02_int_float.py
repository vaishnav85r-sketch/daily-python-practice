"""
Day 2 - int vs float, arithmetic, // and %
Date: 2026-11-30 (IST)

Exercise: 68 kg patient at 12 mg/kg/day split over 3 doses, dispensed as
250 mg tablets. Work out mg per dose, whole tablets with //, leftover with %.

Output:
 mg per dose: 272.0 mg
 total daily mg: 816 mg | tablets: 1| leftover: 22 mg
"""

weight = 68
dose_per_kg = 12
total_daily_mg = (dose_per_kg * weight)
mg_per_dose = total_daily_mg / 3
tablets = mg_per_dose // 250
leftover = mg_per_dose % 250
print(f" mg per dose: {mg_per_dose} mg")
print(f" total daily mg: {total_daily_mg} mg | tablets: {int(tablets)}| leftover: {int(leftover)} mg")
