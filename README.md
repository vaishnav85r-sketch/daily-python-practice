<div align="center">

# Daily Python Practice

One exercise a day, written from scratch, with the exact output it prints.
AI & Data Science · medical engineering examples · Day 22

[![Python](https://img.shields.io/badge/Python-3.12-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![Progress](https://img.shields.io/badge/Progress-22%20days-brightgreen?style=for-the-badge)](https://github.com/vaishnav85r-sketch/daily-python-practice)
[![Focus](https://img.shields.io/badge/Focus-Medical%20AI%20%C2%B7%20Data%20Science-blue?style=for-the-badge)](https://github.com/vaishnav85r-sketch/daily-python-practice)
[![LinkedIn](https://img.shields.io/badge/LinkedIn-Daily%20post-0077B5?style=for-the-badge&logo=linkedin&logoColor=white)](https://www.linkedin.com/in/vaishnav-nivas-s-438b57431)

</div>

---

## About

I am a first-year AI & Data Science student building Python from the ground up.

Every day I solve one exercise built around a hospital or clinical scenario — ward
readings, sample IDs, dose arithmetic — and I write the code myself. Each file in this
repo is the exercise as I actually wrote it, with the exact lines it prints at the top of
the file. Nothing here is copied from a tutorial, and nothing is cleaned up after the fact.

Every day's exercise also goes out as a post on [LinkedIn](https://www.linkedin.com/in/vaishnav-nivas-s-438b57431),
with the code and its output as the proof.

| | |
|---|---|
| **Course** | B.Tech AI & Data Science, first year |
| **Syllabus** | 24AIM101 — Computational Thinking, Programming & Problem Solving |
| **Started** | 29 November 2026 |
| **Pace** | One exercise a day; two topics a day from Day 6 |
| **Track** | 18 days for 24AIM101, Days 19-20 on 24AIM141, then an off-syllabus track from Day 21 (generators, decorators, scikit-learn) |
| **Daily post** | [LinkedIn](https://www.linkedin.com/in/vaishnav-nivas-s-438b57431) |

---

## What a day looks like

Day 13 — recursion vs iteration, wrapped in a class. A wearable monitor sends ECG sample
batches, and the batch count on day `n` follows Fibonacci. The recursive method counts its
own calls; the loop version does not.

```python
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
```

Output:

```
Ward code: Ward-3 |Recursive answer: 144 |Loop answer: 144 |Calls: 465
```

Both answers agree at 144. The call count does not: recursion makes 465 calls for `n = 12`.
That gap is the whole lesson of the day.

Full file: [`day13_recursion_classes.py`](./day13_recursion_classes.py)

---

## Days 1–21

| Day | Topic | File |
|:---:|---|---|
| 1 | f-strings and format specs (printed patient vitals line) | [`day01_fstrings.py`](./day01_fstrings.py) |
| 2 | int vs float, arithmetic, `//` and `%` (dose per kg, BMI) | [`day02_int_float.py`](./day02_int_float.py) |
| 3 | strings: indexing, slicing, split (parsing `"HR:72,BP:120/80"`) | [`day03_strings.py`](./day03_strings.py) |
| 4 | lists: indexing, append, remove, sort (hourly readings) | [`day04_lists.py`](./day04_lists.py) |
| 5 | list comprehensions and nested lists (abnormal readings only) | [`day05_list_comprehensions.py`](./day05_list_comprehensions.py) |
| 6 | tuples + dictionaries: immutability, packing, `get`, update | [`day06_tuples_dictionaries.py`](./day06_tuples_dictionaries.py) |
| 7 | sets + functions: union, intersection, `def`, return, scope | [`day07_functions.py`](./day07_functions.py) |
| 8 | if / elif / else + loops inside functions: thresholds, first match | [`day08_functions_conditions.py`](./day08_functions_conditions.py) |
| 9 | file handling: `open`, read, readlines, write, append, csv | [`day09_file_handling.py`](./day09_file_handling.py) |
| 10 | `try` / `except` and validation + linear search | [`day10_try_except_search.py`](./day10_try_except_search.py) |
| 11 | pseudocode, counting comparisons, O(n) vs O(n²) + bubble sort | [`day11_bubble_sort.py`](./day11_bubble_sort.py) |
| 12 | binary search + recursion I: base case and call stack | [`day12_binary_search_recursion.py`](./day12_binary_search_recursion.py) |
| 13 | recursion II: Fibonacci, recursion vs iteration + classes | [`day13_recursion_classes.py`](./day13_recursion_classes.py) |
| 14 | encapsulation (properties, getters, setters) + inheritance (`super()`) | [`day14_encapsulation_inheritance.py`](./day14_encapsulation_inheritance.py) |
| 15 | polymorphism (method overriding, duck typing) + `statistics`, `math` | [`day15_polymorphism_libraries.py`](./day15_polymorphism_libraries.py) |
| 16 | numpy: arrays, shape, dtype, slicing, vectorised maths, boolean masks | [`day16_numpy_arrays.py`](./day16_numpy_arrays.py) |
| 17 | pandas: DataFrame, `head`/`shape`, boolean filtering, `groupby`, missing data | [`day17_pandas.py`](./day17_pandas.py) |
| 18 | matplotlib + seaborn: bar chart, line plot with legend, heatmap, argmax lookup | [`day18_matplotlib_seaborn.py`](./day18_matplotlib_seaborn.py) |
| 19 | UML class diagram + Observer pattern: interface, subject, two observers, `detach` | [`day19_uml_observer.py`](./day19_uml_observer.py) |
| 20 | Command pattern: command interface, receiver (`InfusionPump`), concrete command, invoker (`NurseStation`) | [`day20_command_pattern.py`](./day20_command_pattern.py) |
| 21 | generators: `yield`, lazy evaluation, memory | [`day21_generators.py`](./day21_generators.py) |
| 22 | closures and decorators: wrapper function, `@` syntax, `*args`/`**kwargs` | [`day22_decorators.py`](./day22_decorators.py) |

---

## Progress log

| Day | Date | Topic | Result | Post |
|:---:|---|---|:---:|---|
| 1 | 2026-11-29 | f-strings and format specs | correct | [post](https://www.linkedin.com/feed/update/urn:li:share:7532879754400645120) |
| 2 | 2026-11-30 | int vs float, `//` and `%` | correct | [post](https://www.linkedin.com/feed/update/urn:li:share:7533114796150284288) |
| 3 | 2026-12-01 | strings, slicing, split | correct | [post](https://www.linkedin.com/posts/vaishnav-nivas-s-438b57431_python-medicalai-healthtech-activity-7533420069209575424-qrsM) |
| 4 | 2026-12-01 | lists (hourly temperature readings) | correct | [post](https://www.linkedin.com/posts/vaishnav-nivas-s-438b57431_python-medicalai-datascience-activity-7533420139166453760-JGlz) |
| 5 | 2026-12-03 | list comprehensions, nested lists | correct | [post](https://www.linkedin.com/feed/update/urn:li:share:7534183308071460865) |
| 6 | 2026-12-04 | tuples + dictionaries (bed occupancy) | correct | [post](https://www.linkedin.com/feed/update/urn:li:share:7534515893213483009) |
| 7 | 2026-12-06 | sets + functions (shared sample IDs) | correct | [post](https://www.linkedin.com/feed/update/urn:li:share:7535351304349536257) |
| 8 | 2026-12-07 | if / elif / else + loops in functions | correct | [post](https://www.linkedin.com/feed/update/urn:li:share:7535604221254057984) |
| 9 | 2026-12-08 | file handling: write, read back, filter | correct | [post](https://www.linkedin.com/feed/update/urn:li:share:7535950972830015488) |
| 10 | 2026-12-12 | try / except validation + linear search | correct | [post](https://www.linkedin.com/feed/update/urn:li:share:7537498269027971072) |
| 11 | 2026-12-13 | algorithm cost, counting comparisons, bubble sort | correct | [post](https://lnkd.in/p/gD9TsDmw) |
| 12 | 2026-12-14 | binary search + recursion I | correct | [post](https://lnkd.in/p/gPpFqgeq) |
| 13 | 2026-12-15 | recursion II + classes and objects | correct | [post](https://lnkd.in/p/gy8fHysy) |
| 14 | 2026-12-16 | encapsulation + inheritance | correct | [post](https://www.linkedin.com/feed/update/urn:li:ugcPost:7539031061872197632) |
| 15 | 2026-12-17 | polymorphism + standard libraries | correct | [post](https://www.linkedin.com/feed/update/urn:li:ugcPost:7539247673946787840) |
| 16 | 2026-12-18 | numpy: arrays, shape, dtype, slicing, masks | correct | [post](https://www.linkedin.com/feed/update/urn:li:share:7539696111649927168) |
| 17 | 2026-12-19 | pandas: filtering, groupby, missing data | correct | [post](https://www.linkedin.com/feed/update/urn:li:ugcPost:7539930446542041088) |
| 18 | 2026-12-20 | matplotlib + seaborn: bar, line, heatmap | correct | [post](https://www.linkedin.com/feed/update/urn:li:ugcPost:7540358754324819968) |
| 19 | 2026-12-21 | UML class diagram + Observer pattern | correct | [post](https://www.linkedin.com/feed/update/urn:li:ugcPost:7540836258126917632) |
| 20 | 2026-12-23 | Command pattern: receiver, command, invoker | correct | [post](https://www.linkedin.com/feed/update/urn:li:ugcPost:7541497146806636545) |
| 21 | 2026-12-24 | generators: `yield`, lazy evaluation, memory | correct | [post](https://www.linkedin.com/feed/update/urn:li:ugcPost:7541813315854065664) |
| 22 | 2026-12-25 | closures and decorators: wrapper, `@`, `*args` | correct | [post](https://www.linkedin.com/feed/update/urn:li:ugcPost:7542226675124719617) |

Days 1–22 complete, every file run and its output checked.

---

## Extra practice

[`extra/day07b_ward_codes.py`](./extra/day07b_ward_codes.py) — a second attempt at Day 7
(sets + functions) done on 2026-12-09. Not counted in the 18 days; kept because the first
version had two `NameError` mistakes worth remembering.

---

## How to run

```bash
git clone https://github.com/vaishnav85r-sketch/daily-python-practice.git
cd daily-python-practice
python3 day14_encapsulation_inheritance.py
```

Standard library plus `numpy` and `pandas` — `pip install -r requirements.txt`.

---

## Note on data

Every patient, dose, reading and ward code in this repo is invented for practice. No real
patient data, no real records, no clinical guidance. The scenarios are hypothetical.

---

<div align="center">

Learning in public, one day at a time.

[![LinkedIn](https://img.shields.io/badge/Follow%20on-LinkedIn-0077B5?style=flat-square&logo=linkedin&logoColor=white)](https://www.linkedin.com/in/vaishnav-nivas-s-438b57431)

</div>
