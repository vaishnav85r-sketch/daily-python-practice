"""
Day 13 - recursion II (Fibonacci, recursion vs iteration) + classes and objects
Date: 2026-12-15 (IST)

Exercise: a wearable monitor at a district hospital sends ECG sample batches,
and the batch count on day n follows Fibonacci (0, 1, 1, 2, 3, 5, 8, ...).
Write a class BatchPlanner with __init__(ward_code) storing the ward code and a
call counter, batch_recursive(n) returning the n-th count by recursion (base
case n < 2) while counting every call, batch_loop(n) returning the same number
with a loop, and report(n) printing the ward code, both answers and the count.
Run it for n = 12 and compare the call count with n.

Output:
Ward code: Ward-3 |Recursive answer: 144 |Loop answer: 144 |Calls: 465
"""


class BatchPlanner:
  def __init__(self, ward_code):
    self.calls = 0
    self.ward_code = ward_code

  def recursive(self, n):
   self.calls += 1
   if n < 2:
    return n
   return self.recursive(n-1) + self.recursive(n-2)

  def batch_loop(self, n):
    a, b = 0, 1
    for i in range(n):
      a, b = b, a+b
    return a

  def report(self, n):
    r = self.recursive(n)
    l = self.batch_loop(n)
    w = self.ward_code
    c = self.calls

    print("Ward code:", w ,"|" "Recursive answer:", r ,"|" "Loop answer:", l, "|" "Calls:", c)

p = BatchPlanner("Ward-3")
p.report(12)
