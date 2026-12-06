"""
Day 7 - sets + functions (def, parameters, return, scope)
Date: 2026-12-06 (IST)

Exercise:
Two lab batches of sample IDs. Write a function repeat_samples(batch_list,
other_batch) that returns a sorted list of the IDs present in both batches,
and print how many unique samples batch_1 actually contains.

Output:
{'S-12', 'S-18'}
4 ['S-12', 'S-18']
"""

batch_1 = ["S-11", "S-12", "S-11", "S-15", "S-18", "S-12"]
batch_2 = {"S-12", "S-18", "S-21"}
def repeat_samples(batch_list, other_batch):
  return set(batch_list) & other_batch
unique_samples = repeat_samples(batch_1, batch_2)
print(unique_samples)
print(len(set(batch_1)), sorted(unique_samples))

# Fixed: line 4 needed set(batch_list) - & works set-to-set, and batch_list
# arrives as a list. Line 7 first read unique_sample(batch_1), a name that does
# not exist; it needs set(batch_1). The call on line 5 first passed the
# parameter names batch_list / other_batch, which only exist inside the
# function (NameError) - it must pass batch_1 and batch_2.
