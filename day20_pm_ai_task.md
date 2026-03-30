# Part D — AI-Augmented Task (PM Session)

## Prompt Used

> "Explain normal distribution, Z-score, and hypothesis testing with a simple Python example."

---

## AI Output (Summary)

### Normal Distribution

A bell-shaped, symmetric probability distribution defined by two parameters:
- **μ (mean):** Centre of the distribution
- **σ (standard deviation):** Spread / width of the bell

~68% of data falls within 1σ, ~95% within 2σ, ~99.7% within 3σ (Empirical Rule).

```python
import numpy as np
import matplotlib.pyplot as plt

data = np.random.normal(loc=50, scale=10, size=1000)
plt.hist(data, bins=40, color="#4f72c4", edgecolor="white")
plt.title("Normal Distribution (μ=50, σ=10)")
plt.xlabel("Value"); plt.ylabel("Frequency")
plt.show()
```

---

### Z-Score (Standardisation)

The Z-score transforms any normal distribution into the **Standard Normal Distribution** (mean=0, std=1).

**Formula:** `Z = (x - μ) / σ`

```python
def z_score(x, mean, std):
    return (x - mean) / std

data = [45, 50, 60, 70, 80]
mean, std = 60, 10

z_scores = [z_score(x, mean, std) for x in data]
print(z_scores)   # [-1.5, -1.0, 0.0, 1.0, 2.0]
```

**Why it matters:**
- Makes different datasets comparable on the same scale
- Identifies outliers: |Z| > 2 or 3 flags unusual values
- Required for many ML algorithms (SVM, KNN, gradient descent)

---

### Hypothesis Testing

A framework for making data-driven decisions under uncertainty.

```python
import math
import numpy as np

sample = np.random.normal(loc=52, scale=10, size=30)
mu_0   = 50     # Null hypothesis: population mean = 50
sigma  = 10     # Known population std
n      = len(sample)

x_bar  = np.mean(sample)
z_stat = (x_bar - mu_0) / (sigma / math.sqrt(n))

print(f"Z-statistic : {z_stat:.4f}")
print("Reject H0" if abs(z_stat) > 1.96 else "Fail to reject H0")
```

- **H₀ (Null):** Population mean = 50 (no effect)
- **H₁ (Alternative):** Population mean ≠ 50
- **p-value < 0.05 / |Z| > 1.96:** Reject H₀

---

## Evaluation

| Criterion | Assessment |
|---|---|
| **Correctness** | ✅ All formulas are statistically accurate; Z-score and Z-test correctly implemented |
| **Code Quality** | ✅ Code is clean, concise, and runs without errors |
| **Clarity** | ✅ Concepts explained progressively — normal → Z-score → hypothesis test; beginner-friendly |
| **Practical Relevance** | ✅ Explains *why* Z-score matters in ML contexts |
| **Areas to Improve** | Could extend to compute an actual p-value using the standard normal CDF rather than just comparing against 1.96 |

**Verdict:** The AI output is correct, well-structured, and directly runnable. The progression from distribution → standardisation → hypothesis testing flows naturally and covers all three topics comprehensively.
