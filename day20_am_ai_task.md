# Part D — AI-Augmented Task (AM Session)

## Prompt Used

> "Explain Python dunder methods with examples for beginners and include a custom class implementation."

---

## AI Output (Summary)

### What are Dunder Methods?

Dunder (double underscore) methods, also called **magic methods**, are special Python methods that begin and end with `__`. They allow you to define how objects of your class behave with built-in Python operations like `+`, `-`, `print()`, `len()`, etc.

> Python calls these automatically — you never call `__add__` directly; Python calls it when you write `a + b`.

---

### Common Dunder Methods

| Method | Triggered by | Purpose |
|---|---|---|
| `__init__` | `ClassName()` | Constructor / initialiser |
| `__str__` | `print(obj)`, `str(obj)` | Human-readable string |
| `__repr__` | `repr(obj)`, REPL display | Developer-readable string |
| `__add__` | `obj1 + obj2` | Addition |
| `__len__` | `len(obj)` | Length |
| `__eq__` | `obj1 == obj2` | Equality check |

---

### AI-Generated Custom Class Example

```python
class Book:
    def __init__(self, title, pages):
        self.title = title
        self.pages = pages

    def __str__(self):
        return f"'{self.title}' ({self.pages} pages)"

    def __repr__(self):
        return f"Book(title='{self.title}', pages={self.pages})"

    def __add__(self, other):
        # Merge two books into a combined volume
        combined_title = f"{self.title} & {other.title}"
        combined_pages = self.pages + other.pages
        return Book(combined_title, combined_pages)

    def __len__(self):
        return self.pages

    def __eq__(self, other):
        return self.title == other.title and self.pages == other.pages


# Usage
b1 = Book("Python Basics", 300)
b2 = Book("Advanced Python", 450)

print(b1)            # 'Python Basics' (300 pages)
print(repr(b2))      # Book(title='Advanced Python', pages=450)
print(b1 + b2)       # 'Python Basics & Advanced Python' (750 pages)
print(len(b1))       # 300
print(b1 == b2)      # False
```

---

## Evaluation

| Criterion | Assessment |
|---|---|
| **Correctness of Examples** | ✅ All dunder methods are used correctly and trigger at the right moments |
| **Class Implementation** | ✅ The `Book` class is complete, well-structured, and runnable without modification |
| **Beginner Clarity** | ✅ Explanation is approachable — avoids jargon, uses real analogies |
| **Coverage** | ✅ Covers `__init__`, `__str__`, `__repr__`, `__add__`, `__len__`, `__eq__` — a solid beginner set |
| **Areas to Improve** | Could add `__lt__` / `__gt__` for comparison operators, and explain `__repr__` vs `__str__` distinction more explicitly |

**Verdict:** The AI output is correct, beginner-friendly, and directly usable. The custom class implementation runs cleanly and demonstrates the core concept — that dunder methods let you make your objects behave like built-in Python types.
