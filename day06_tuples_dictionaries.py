"""
Day 6 - tuples and dictionaries
Date: 2026-12-04 (IST)

Exercise: ward bed counts are stored as tuples inside a dictionary. Print the
occupancy for wards "3B", "5A" and "7C" as "17/20 beds (85.0)%, unpacking each
tuple into two named variables, and using .get() so the missing ward 7C prints
"no record" instead of raising a KeyError.

Output:
ward 3B : 17/20 beds (85.0)%
ward 5A : 12/12 beds (100.0)%
ward 7C : no record
"""

ward_beds = {"3B" : (20, 17), "5A" : (12, 12)}
t_beds_3B, a_beds_3B = ward_beds["3B"]
t_beds_5A, a_beds_5A = ward_beds["5A"]
percent_3B = (a_beds_3B / t_beds_3B) * 100
percent_5A = (a_beds_5A / t_beds_5A) * 100
print(f"ward 3B : {a_beds_3B}/{t_beds_3B} beds ({percent_3B})%")
print(f"ward 5A : {a_beds_5A}/{t_beds_5A} beds ({percent_5A})%")
print(f"ward 7C : {ward_beds.get('7C', 'no record')}")
