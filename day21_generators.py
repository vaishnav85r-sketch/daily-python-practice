"""
Day 21 - generators: yield, lazy evaluation, memory
Date: 2026-12-24 (IST)

Exercise: A cardiac ward logs heart rates in beats per minute. Write a Python
program with a generator function tachy_cases(rates) that yields each rate
above 100, one at a time. Create the generator object, take the first two
flagged rates with next(), then consume the rest with a for loop and print how
many rates were flagged in total. Print the type of the object the function
returns as well.

Output:
generator
101
105
--- for loop begins---
108
110
--- for loop ends---
Count: 4
"""

def tachy_cases(rates, limit = 100):
  for r in rates:
    if r > limit:
      yield r

ward = [92, 73, 84, 101, 105, 108, 110]
t = tachy_cases(ward)
print(type(t).__name__)
print(next(t))
print(next(t))
count = 0
print("--- for loop begins---")
for r in t:
  count += 1
  print(r)
print("--- for loop ends---")
print("Count:", count + 2)
