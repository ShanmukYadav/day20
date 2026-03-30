# Week 04 · Day 20 — Assignment

**PG Diploma · AI-ML & Agentic AI Engineering · IIT Gandhinagar**

| Field | Detail |
|---|---|
| **Student** | Shanmuk Kukati |
| **Roll No.** | 26171023 |
| **Study Group** | 4 |
| **Week / Day** | Week 04 · Day 20 |
| **Deadline** | 19/03/2026 · 09:15 AM |
| **Submission** | LMS + GitHub Repository |

---

## Repository Structure

```
Week04_Day20/
├── AM_Session/
│   ├── day20_am.py              # All AM parts: loops, while, tuples, *args, **kwargs, OOP, dunders
│   └── day20_am_ai_task.md      # Part D — AI prompt, output & evaluation
│
├── PM_Session/
│   ├── day20_pm.py              # All PM parts: normal dist, Z-score, hypothesis testing
│   ├── day20_pm_ai_task.md      # Part D — AI prompt, output & evaluation
│   ├── q1_original_histogram.png     # Generated: original normal distribution
│   ├── q2_standard_histogram.png     # Generated: Z-standardised distribution
│   └── q_normal_vs_standard.png      # Generated: side-by-side comparison
│
└── README.md                    # This file
```

---

## AM Session

**Topics:** Loops · While Loops · Dictionary · Tuple · `*args` · `**kwargs` · Classes & Objects · Dunder Methods

### Coverage

| Part | Description | Weight |
|---|---|---|
| **A** | Max/min via loops; frequency dict; reverse number & palindrome (while); tuple→dict conversion; max-value key; `*args` sum/average; `**kwargs` top student | 40% |
| **B** | `Vector` class with `__add__`, `__sub__`, `__mul__`, `__rmul__`, `__repr__`, `__eq__` dunder methods | 30% |
| **C** | Conceptual answers (Q1, Q3) + `Student` class with `grade()` and `__str__` | 20% |
| **D** | AI prompt on dunder methods — documented, code tested and evaluated | 10% |

### How to Run

```bash
cd AM_Session
python day20_am.py
```

**Expected output:**
- Max/min and frequency of a sample list
- Reversed numbers and palindrome checks for [123, 121, 4567, 1001]
- Tuple-to-dict conversion and highest-value key lookup
- `*args` sum and average for (10, 20, 30, 40, 50)
- `**kwargs` top student from {Alice:88, Bob:95, Charlie:72, Diana:91}
- Vector arithmetic demonstrations
- Student grade and detail display for three students

---

## PM Session

**Topics:** Normal Distribution · Standard Normal Distribution · Hypothesis Testing · Descriptive Statistics

### Coverage

| Part | Description | Weight |
|---|---|---|
| **A** | Normal dataset (n=1000); manual stats; Z-score standardisation + verification; student marks with outlier detection; one-sample Z-test; false positive rate simulation (1000 runs) | 40% |
| **B** | Normal vs Standard Normal — plot and compare; two-group mean comparison | 30% |
| **C** | Conceptual answers (Q1, Q3) + standalone `z_score(x, mean, std)` function applied to a dataset | 20% |
| **D** | AI prompt on normal distribution, Z-score, and hypothesis testing — documented and evaluated | 10% |

### How to Run

```bash
cd PM_Session
python day20_pm.py
```

**Expected output:**
- Manual mean, variance, std dev for synthetic normal dataset
- Z-score verification: mean ≈ 0.000, std ≈ 1.000
- Student marks: descriptive stats + outliers at |Z| > 2 and |Z| > 3
- One-sample Z-test result (H₀: μ = 70)
- False positive rate simulation result (~0.05, matching α by design)
- `q1_original_histogram.png` — original distribution plot
- `q2_standard_histogram.png` — standardised distribution plot
- `q_normal_vs_standard.png` — side-by-side comparison
- Group A vs Group B mean comparison

---

## Dependencies

```bash
pip install numpy matplotlib
```

| Library | Version | Purpose |
|---|---|---|
| `numpy` | ≥ 1.24 | Random sampling, array operations |
| `matplotlib` | ≥ 3.7 | Histogram and distribution plots |

> All statistical computations (mean, variance, std dev, Z-score, t-statistic) are implemented **manually from scratch** using Python loops and math — no `statistics`, `scipy.stats`, or shortcut built-ins — in compliance with the assignment rubric.

---

## Key Concepts Covered

### AM Session

**`*args` vs `**kwargs`**

| Feature | `*args` | `**kwargs` |
|---|---|---|
| Type | Positional arguments | Keyword arguments |
| Data structure | Tuple | Dictionary |
| Use case | Unknown number of values | Named parameters |
| Example | `sum_and_average(1, 2, 3)` | `top_student(Alice=90, Bob=85)` |

**Dunder Methods**

Special methods that let Python objects integrate with built-in operators and functions. They are identified by the double-underscore prefix and suffix (`__method__`).

| Method | Operator / Function | Purpose |
|---|---|---|
| `__init__` | `ClassName()` | Object initialisation |
| `__str__` | `str()` / `print()` | Human-readable output |
| `__repr__` | `repr()` / REPL | Developer-readable output |
| `__add__` | `+` | Addition overloading |
| `__eq__` | `==` | Equality comparison |

---

### PM Session

**Normal vs Standard Normal Distribution**

| Property | Normal | Standard Normal |
|---|---|---|
| Mean | Any μ | 0 |
| Std Dev | Any σ | 1 |
| Formula | f(x; μ, σ) | f(z; 0, 1) |
| Conversion | — | Z = (X − μ) / σ |

**Hypothesis Testing — One-Sample Z-Test**

1. State H₀ (null) and H₁ (alternative)
2. Compute Z-statistic: `Z = (x̄ − μ₀) / (σ / √n)`
3. Compare |Z| against critical value (1.96 for α=0.05, two-tailed)
4. If |Z| > 1.96 → Reject H₀; otherwise Fail to reject H₀

**False Positive Rate Simulation**

When H₀ is true, the probability of incorrectly rejecting it equals the significance level α. Simulating 1000 tests confirms this empirically — the estimated false positive rate converges to ~0.05, validating the theoretical guarantee.

---

## Interview Answers

### AM — Q1: `*args` vs `**kwargs`

- **`*args`** collects extra positional arguments into a tuple. Use it when the number of inputs is unknown but order matters (e.g., a variadic sum function).
- **`**kwargs`** collects extra keyword arguments into a dictionary. Use it when arguments are named and optional (e.g., configuration settings, student mark lookups).

Both can be combined: `def f(*args, **kwargs)` — positional first, then named.

### AM — Q3: Dunder Methods

Dunder (magic) methods are special Python methods that enable operator overloading and integration with Python's built-in protocols. They make custom objects behave like native Python types.

Three examples:
1. `__add__` — called by `+`; allows two custom objects to be added together
2. `__str__` — called by `print()` and `str()`; defines the human-readable representation
3. `__len__` — called by `len()`; returns the logical size of the object

Without dunder methods, Python wouldn't know how to add two `Vector` objects, print a `Student`, or measure the length of a custom collection.

### PM — Q1: Normal vs Standard Normal Distribution

The **normal distribution** is a family of bell curves parameterised by mean μ and standard deviation σ. The **standard normal distribution** is a specific member with μ=0 and σ=1. Any normal distribution can be converted to standard normal using the Z-score formula: `Z = (X − μ) / σ`. This is useful because all standard normal probabilities can be looked up in a single Z-table, regardless of the original scale.

### PM — Q3: Hypothesis Testing

- **Null Hypothesis (H₀):** The default assumption — no effect or difference exists (e.g., "the population mean equals 70").
- **Alternative Hypothesis (H₁):** Contradicts H₀ — a difference does exist.
- **p-value:** Probability of seeing data as extreme as observed, *if H₀ were true*. Small p-value = evidence against H₀.
- **Significance Level (α):** Decision threshold (commonly 0.05). If p < α → reject H₀. Equivalently, if |Z| > z_critical → reject H₀.

*Example:* Testing if average student marks differ from 70. H₀: μ = 70. If Z = 2.5 > 1.96, we reject H₀ at α = 0.05 and conclude the true mean is statistically different from 70.

---

*Submitted by Shanmuk Kukati · Roll No. 26171023 · Week 04 · Day 20*
