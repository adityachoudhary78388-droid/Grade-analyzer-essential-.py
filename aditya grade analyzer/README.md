# Grade Analyzer

A console program written in Python that reads student marks, validates them,
assigns grades and prints a result table with class statistics.

**Author:** Aditya Choudhary (Roll no. 2501420063)
**Program:** B.Tech CSE (Data Science)
**Course:** Essentials of Data Science

## Features
- Reads a name and marks for 5 subjects per student
- Rejects text, negative numbers and marks above 100
- Calculates total marks and percentage
- Assigns a grade and pass or fail
- Prints class average, highest, lowest, pass/fail count and grade counts

## Grading rules
| Percentage | Grade | Result |
|-----------|-------|--------|
| 90 - 100  | A+    | Pass   |
| 80 - 89   | A     | Pass   |
| 70 - 79   | B     | Pass   |
| 60 - 69   | C     | Pass   |
| 40 - 59   | D     | Pass   |
| Below 40  | F     | Fail   |

## How to run
Python 3 is required. No extra packages are needed.

```bash
python grade_analyzer.py
```

## Python concepts used
Variables and constants, conditionals, loops, functions, lists and dictionaries,
string formatting, exception handling, and built-ins such as `sum()`, `max()`,
`min()` and `len()`.
