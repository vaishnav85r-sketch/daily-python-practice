"""
Day 22 - closures and decorators: wrapper function, @ syntax, *args/**kwargs
Date: 2026-12-25 (IST)

Exercise: Write a decorator log_result that prints the function's name and the
arguments it was called with, calls the function, and returns the function's
result. Apply it with @ to dose_status(weight_kg), which returns "review" when
the weight is under 40 kg and "standard" otherwise. Call dose_status(35) and
dose_status(52) and show the output.

Output:
decorator name: dose_status
(35,)
review
decorator name: dose_status
(52,)
standard
"""

def log_result(func):
  def wrapper(*args, **kwargs):
    result = func(*args, **kwargs)
    print("decorator name:", func.__name__)
    print(args)
    return result
  return wrapper
@log_result
def dose_status(weight):
  if weight < 40:
    return "review"
  else:
    return "standard"

print(dose_status(35))
print(dose_status(52))
