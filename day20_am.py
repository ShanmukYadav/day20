"""
Assignment — Week 04 · Day 20 (AM Session)
PG Diploma · AI-ML & Agentic AI Engineering · IIT Gandhinagar
Author : Shanmuk Kukati | Roll No. 26171023
Topics : Loops, While Loops, Dictionary, Tuple, *args, **kwargs, Classes & Objects, Dunder Methods
"""


# ─────────────────────────────────────────────
# PART A — Concept Application (40%)
# ─────────────────────────────────────────────

# Q1 — Find max/min and frequency using only loops
def find_max_min(data: list):
    """Return (max, min) of a list using only loops — no built-ins."""
    maximum = data[0]
    minimum = data[0]
    for x in data[1:]:
        if x > maximum:
            maximum = x
        if x < minimum:
            minimum = x
    return maximum, minimum


def frequency_count(data: list) -> dict:
    """Count frequency of each element using a loop and a dictionary."""
    freq = {}
    for x in data:
        if x in freq:
            freq[x] += 1
        else:
            freq[x] = 1
    return freq


# Q2 — While loop: reverse a number & palindrome check
def reverse_number(n: int) -> int:
    """Reverse digits of a number using a while loop."""
    reversed_n = 0
    n = abs(n)
    while n > 0:
        digit = n % 10
        reversed_n = reversed_n * 10 + digit
        n //= 10
    return reversed_n


def is_palindrome(n: int) -> bool:
    """Check if a number is a palindrome using a while loop."""
    return n == reverse_number(n)


# Q3 — Tuples → dict, find key with highest value
def tuples_to_dict(pairs: list) -> dict:
    """Convert [(key, value), ...] to a dict without using dict() built-in."""
    result = {}
    for pair in pairs:
        result[pair[0]] = pair[1]
    return result


def key_with_max_value(d: dict):
    """Return the key with the highest value using only loops."""
    max_key = None
    max_val = None
    for k, v in d.items():
        if max_val is None or v > max_val:
            max_val = v
            max_key = k
    return max_key


# Q4 — *args: sum and average
def sum_and_average(*args) -> tuple:
    """Accept multiple numbers; return (sum, average) without using sum()."""
    total = 0
    count = 0
    for n in args:
        total += n
        count += 1
    average = total / count if count > 0 else 0
    return total, average


# Q5 — **kwargs: student marks → highest scorer
def top_student(**kwargs) -> tuple:
    """
    Accept student_name=marks as kwargs.
    Return (name, marks) of the student with the highest marks.
    """
    best_name = None
    best_marks = None
    for name, marks in kwargs.items():
        if best_marks is None or marks > best_marks:
            best_marks = marks
            best_name = name
    return best_name, best_marks


# ─────────────────────────────────────────────
# PART B — Stretch: Custom Vector Class (30%)
# ─────────────────────────────────────────────

class Vector:
    """
    A mathematical vector implemented with dunder methods.

    Supports:
        - Addition      : v1 + v2
        - Subtraction   : v1 - v2
        - Scalar mult.  : v * scalar  or  scalar * v
        - Representation: repr(v)
        - Equality      : v1 == v2
    """

    def __init__(self, *components):
        self.components = tuple(components)

    def __add__(self, other):
        if len(self.components) != len(other.components):
            raise ValueError("Vectors must have the same dimension for addition.")
        result = tuple(a + b for a, b in zip(self.components, other.components))
        return Vector(*result)

    def __sub__(self, other):
        if len(self.components) != len(other.components):
            raise ValueError("Vectors must have the same dimension for subtraction.")
        result = tuple(a - b for a, b in zip(self.components, other.components))
        return Vector(*result)

    def __mul__(self, scalar):
        """Scalar multiplication: Vector * number."""
        if not isinstance(scalar, (int, float)):
            raise TypeError("Scalar must be a number.")
        result = tuple(a * scalar for a in self.components)
        return Vector(*result)

    def __rmul__(self, scalar):
        """Support number * Vector as well."""
        return self.__mul__(scalar)

    def __repr__(self):
        return f"Vector{self.components}"

    def __eq__(self, other):
        return self.components == other.components


# ─────────────────────────────────────────────
# PART C — Interview Ready (20%)
# ─────────────────────────────────────────────

# Q2 — Student class with grade and __str__
class Student:
    """
    Represents a student with name and marks.

    Methods:
        calculate_grade() → 'A', 'B', or 'C'
        __str__()         → formatted display
    """

    def __init__(self, name: str, marks: float):
        self.name  = name
        self.marks = marks

    def calculate_grade(self) -> str:
        """Return grade based on marks: A >= 80, B >= 60, else C."""
        if self.marks >= 80:
            return "A"
        elif self.marks >= 60:
            return "B"
        return "C"

    def __str__(self) -> str:
        return (
            f"Student : {self.name}\n"
            f"Marks   : {self.marks}/100\n"
            f"Grade   : {self.calculate_grade()}"
        )


# ─────────────────────────────────────────────
# PART D — AI-Augmented Task (10%)
# (see day20_am_ai_task.md for prompt & evaluation)
# ─────────────────────────────────────────────


# ─────────────────────────────────────────────
# DEMO / RUNNER
# ─────────────────────────────────────────────
if __name__ == "__main__":
    print("=" * 55)
    print("  Day 20 AM — Python OOP & Fundamentals")
    print("=" * 55)

    # Q1
    data = [3, 1, 7, 2, 9, 4, 7, 3, 1]
    mx, mn = find_max_min(data)
    freq   = frequency_count(data)
    print("\n── Part A Q1 ──")
    print(f"  Data      : {data}")
    print(f"  Max       : {mx}  |  Min : {mn}")
    print(f"  Frequency : {freq}")

    # Q2
    print("\n── Part A Q2 ──")
    for n in [123, 121, 1221, 100]:
        rev = reverse_number(n)
        pal = is_palindrome(n)
        print(f"  {n} → reversed: {rev} | palindrome: {pal}")

    # Q3
    print("\n── Part A Q3 ──")
    pairs = [("a", 10), ("b", 25), ("c", 5), ("d", 18)]
    d     = tuples_to_dict(pairs)
    top_k = key_with_max_value(d)
    print(f"  Tuples -> dict      : {d}")
    print(f"  Key with max value  : '{top_k}' ({d[top_k]})")

    # Q4
    print("\n── Part A Q4 ──")
    total, avg = sum_and_average(10, 20, 30, 40, 50)
    print(f"  Numbers : 10, 20, 30, 40, 50")
    print(f"  Sum     : {total}  |  Average : {avg}")

    # Q5
    print("\n── Part A Q5 ──")
    name, marks = top_student(Alice=82, Bob=91, Charlie=74, Diana=88)
    print(f"  Top student : {name} ({marks} marks)")

    # Part B — Vector
    print("\n── Part B: Vector Class ──")
    v1 = Vector(1, 2, 3)
    v2 = Vector(4, 5, 6)
    print(f"  v1        : {v1}")
    print(f"  v2        : {v2}")
    print(f"  v1 + v2   : {v1 + v2}")
    print(f"  v1 - v2   : {v1 - v2}")
    print(f"  v1 * 3    : {v1 * 3}")
    print(f"  2 * v2    : {2 * v2}")
    print(f"  v1 == v1  : {v1 == v1}")
    print(f"  v1 == v2  : {v1 == v2}")

    # Part C — Student
    print("\n── Part C Q2: Student Class ──")
    students = [Student("Shanmuk", 75), Student("Alice", 92), Student("Bob", 55)]
    for s in students:
        print(f"\n{s}")

    print("\n" + "=" * 55)
