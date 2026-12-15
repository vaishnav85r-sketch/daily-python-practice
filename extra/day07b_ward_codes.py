"""
Day 7 (repeat practice) - sets + functions (def, parameters, return, scope)
Date: 2026-12-09 (IST)

Exercise:
Two wards of a district hospital log the diagnosis codes of patients
discharged this week, with repeats. Write compare_wards(codes_a, codes_b) that
prints each ward's entry and unique counts, and returns a tuple of three sorted
lists: codes in both wards, codes only in ward A, codes only in ward B.

Output:
Ward A: 6 entries, 4 unique codes
Ward B: 5 entries, 4 unique codes
shared code: ['E11', 'I10']
unique to ward A: ['J18', 'N18']
unique to ward B: ['J44', 'K35']
"""

ward_a = ["J18", "I10", "E11", "J18", "N18", "I10"]
ward_b = ["I10", "K35", "E11", "J44", "K35"]
def compare_wards(codes_a, codes_b):
  u_codes_a = set(codes_a)
  u_codes_b = set(codes_b)
  print(f"Ward A: {len(codes_a)} entries, {len(u_codes_a)} unique codes")
  print(f"Ward B: {len(codes_b)} entries, {len(u_codes_b)} unique codes")
  return sorted(u_codes_a & u_codes_b), sorted(u_codes_a - u_codes_b), sorted(u_codes_b - u_codes_a)
shared, unique_a, unique_b = compare_wards(ward_a, ward_b)
print("shared code:", shared)
print("unique to ward A:", unique_a)
print("unique to ward B:", unique_b)

# Fixed: the call first passed the parameter names codes_a / codes_b, which only
# exist inside the function (NameError) - it must pass ward_a and ward_b. The
# return first handed back the names shared / unique_a / unique_b, which are
# created at the call line, not inside the function (NameError); it must return
# the three sorted() expressions themselves. The print lines first showed the
# whole list where the ward label belongs, and swapped entries with unique.
