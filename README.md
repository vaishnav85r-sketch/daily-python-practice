# Daily Python Practice

Thirty days of Python practice for AI & Data Science / medical engineering,
one exercise a day, with two topics sharing the day from Day 6. Every file in this repo is the exercise as I
wrote it, with the exact output it prints. All patients, doses and readings are
synthetic and invented for practice.

## Curriculum (30 days)

| Day | Topic | File |
|---|---|---|
| 1 | f-strings and format specs (printed patient vitals line) | `day01_fstrings.py` |
| 2 | int vs float, arithmetic, // and % (dose per kg, BMI) | `day02_int_float.py` |
| 3 | strings: indexing, slicing, split (parsing "HR:72,BP:120/80") | `day03_strings.py` |
| 4 | lists: indexing, append, remove, sort (hourly readings) | `day04_lists.py` |
| 5 | list comprehensions and nested lists (abnormal readings only) | `day05_list_comprehensions.py` |
| 6 | tuples + dictionaries: immutability, packing/unpacking, get, update | `day06_tuples_dictionaries.py` |
| 7 | sets + functions: union, intersection, def, parameters, return, scope | `day07_functions.py` |
| 8 | if / elif / else + loops inside functions: thresholds in order, collect vs first match | `day08_functions_conditions.py` |
| 9 | file handling I + II: open, read, readlines, write, append, csv | `day09_file_handling.py` |
| 10 | try / except and validation + linear search | `day10_try_except_search.py` |
| 11 | pseudocode, counting comparisons, O(n) vs O(n squared) + bubble sort | `day11_bubble_sort.py` |
| 12 | binary search + recursion I: base case and call stack | `day12_binary_search_recursion.py` |
| 13 | recursion II: Fibonacci, recursion vs iteration + classes and objects | `day13_recursion_classes.py` |
| 14 | encapsulation + inheritance | — |
| 15 | polymorphism + standard libraries: math, random, statistics, os | — |
| 16 | numpy I + II: arrays, shape, dtype, slicing, vectorised maths, masks | — |
| 17 | pandas I + II: Series, DataFrame, read_csv, filter, groupby, missing data | — |
| 18 | matplotlib + seaborn: line, bar, scatter, distributions, heatmap | — |

Two topics a day from Day 6, still one day number and one exercise. The track closes at Day 18.

## Progress

| Day | Date | Topic | Result |
|---|---|---|---|
| 1 | 2026-11-29 | f-strings and format specs (printed patient vitals line) | correct |
| 2 | 2026-11-30 | int vs float, arithmetic, // and % (dose per kg, BMI) | correct |
| 3 | 2026-12-01 | strings, slicing, split (parsing "HR:72,BP:120/80") | correct |
| 4 | 2026-12-01 | lists (hourly temperature readings) | correct |
| 5 | 2026-12-03 | list comprehensions and nested lists (abnormal SpO2 readings) | correct |
| 6 | 2026-12-04 | tuples + dictionaries (ward bed occupancy, .get on a missing ward) | correct |
| 7 | 2026-12-06 | sets + functions (shared sample IDs, unique count) | correct |
| 8 | 2026-12-07 | if / elif / else + loops inside functions (fever report, first high) | correct |
| 9 | 2026-12-08 | file handling: write readings, read back, filter above 100 into a new file, count them | correct |
| 10 | 2026-12-12 | try / except validation + linear search (clean SpO2 strings, count skips, position of first reading below the limit) | correct |
| 11 | 2026-12-13 | pseudocode + algorithm cost (counting comparisons) and bubble sort (respiratory-rate readings sorted highest to lowest, 15 comparisons) | correct |
| 12 | 2026-12-14 | binary search + recursion I (sorted sample IDs, index of 1178, -1 for a missing ID, 4 halvings for 16 samples) | correct |
| 13 | 2026-12-15 | recursion II + classes and objects (BatchPlanner: recursive Fibonacci counting its own calls, iterative version, 144 vs 144, 465 calls) | correct |

Days 1-13 complete. The plan follows 24AIM101 (Computational Thinking, Programming &
Problem Solving): the syllabus, my Laboratory Record of Exercises 1-17, and my class
notebooks. From Day 6 the pace is two topics a day - one day number, one exercise.

Next up: Day 14, encapsulation + inheritance.
