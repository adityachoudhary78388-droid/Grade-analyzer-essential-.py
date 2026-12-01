"""
Grade Analyzer - a console program that reads student marks,
validates them, assigns grades and prints class statistics.

Author: Aditya Choudhary (Roll no. 2501420063)
Course: Essentials of Data Science, B.Tech CSE (Data Science)
Python Sem 1 concepts: variables, conditionals, loops, functions,
lists/dicts, string formatting and exception handling.
"""

SUBJECTS = ["Maths", "Physics", "Chemistry", "English", "Computer Science"]
MAX_MARKS = 100
PASS_PERCENT = 40


def get_grade(percent):
    """Return the grade for a percentage (highest band is checked first)."""
    if percent >= 90:
        return "A+"
    elif percent >= 80:
        return "A"
    elif percent >= 70:
        return "B"
    elif percent >= 60:
        return "C"
    elif percent >= PASS_PERCENT:
        return "D"
    else:
        return "F"


def read_mark(subject):
    """Ask for one mark until a valid number from 0 to MAX_MARKS is entered."""
    while True:
        try:
            mark = float(input(f"  {subject} marks (0-{MAX_MARKS}): ").strip())
        except ValueError:
            print("  Please enter a number.")
            continue
        if 0 <= mark <= MAX_MARKS:
            return mark
        print(f"  Marks must be between 0 and {MAX_MARKS}.")


def read_count():
    """Ask how many students are in the class."""
    while True:
        try:
            count = int(input("How many students? ").strip())
        except ValueError:
            print("Please enter a whole number.")
            continue
        if count > 0:
            return count
        print("There must be at least 1 student.")


def read_student(number):
    """Read one student's name and marks and return a record (dictionary)."""
    name = input(f"\nStudent {number} name: ").strip() or f"Student {number}"
    marks = [read_mark(subject) for subject in SUBJECTS]
    total = sum(marks)
    percent = total / (MAX_MARKS * len(SUBJECTS)) * 100
    grade = get_grade(percent)
    return {
        "name": name,
        "marks": marks,
        "total": total,
        "percent": percent,
        "grade": grade,
        "result": "Pass" if percent >= PASS_PERCENT else "Fail",
    }


def print_report(students):
    """Print the result table for the whole class."""
    line = "-" * 62
    print("\n" + line)
    print(f"{'Name':<18}{'Total':>8}{'Percent':>10}{'Grade':>8}{'Result':>10}")
    print(line)
    for s in students:
        print(f"{s['name']:<18}{s['total']:>8.1f}{s['percent']:>9.2f}%"
              f"{s['grade']:>8}{s['result']:>10}")
    print(line)


def print_statistics(students):
    """Print class average, highest, lowest, pass count and grade counts."""
    percents = [s["percent"] for s in students]
    best = max(students, key=lambda s: s["percent"])
    worst = min(students, key=lambda s: s["percent"])
    passed = sum(1 for s in students if s["result"] == "Pass")

    print("\nCLASS STATISTICS")
    print(f"Students   : {len(students)}")
    print(f"Average    : {sum(percents) / len(percents):.2f}%")
    print(f"Highest    : {best['name']} ({best['percent']:.2f}%, {best['grade']})")
    print(f"Lowest     : {worst['name']} ({worst['percent']:.2f}%, {worst['grade']})")
    print(f"Pass / Fail: {passed} / {len(students) - passed}")

    counts = {}
    for s in students:
        counts[s["grade"]] = counts.get(s["grade"], 0) + 1
    print("Grades     : " + ", ".join(
        f"{g}: {counts[g]}" for g in ["A+", "A", "B", "C", "D", "F"] if g in counts))


def main():
    print("=" * 30)
    print("      GRADE ANALYZER")
    print("=" * 30)
    print(f"{len(SUBJECTS)} subjects, {MAX_MARKS} marks each, "
          f"pass mark {PASS_PERCENT}%")

    count = read_count()
    students = [read_student(i) for i in range(1, count + 1)]
    print_report(students)
    print_statistics(students)


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\nProgram stopped.")
