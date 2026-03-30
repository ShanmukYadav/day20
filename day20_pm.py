"""
Assignment — Week 04 · Day 20 (PM Session)
PG Diploma · AI-ML & Agentic AI Engineering · IIT Gandhinagar
Author : Shanmuk Kukati | Roll No. 26171023
Topics : Normal Distribution, Standard Normal Distribution, Hypothesis Testing, Descriptive Statistics
"""

import math
import random
import numpy as np
import matplotlib.pyplot as plt


# ─────────────────────────────────────────────
# PART A — Concept Application (40%)
# ─────────────────────────────────────────────

# Q1 — Generate normal dataset, compute stats manually, plot histogram
np.random.seed(42)
dataset = np.random.normal(loc=50, scale=10, size=1000)


def manual_mean(data) -> float:
    return sum(data) / len(data)


def manual_variance(data) -> float:
    mu = manual_mean(data)
    return sum((x - mu) ** 2 for x in data) / len(data)


def manual_std(data) -> float:
    return math.sqrt(manual_variance(data))


q1_mean = manual_mean(dataset)
q1_var  = manual_variance(dataset)
q1_std  = manual_std(dataset)


def plot_normal_histogram(data, save_path="q1_normal_distribution.png"):
    fig, ax = plt.subplots(figsize=(8, 4))
    ax.hist(data, bins=40, color="#4f72c4", edgecolor="white", linewidth=0.5)
    ax.axvline(manual_mean(data), color="#e04b4b", linewidth=2,
               label=f"Mean = {manual_mean(data):.2f}")
    ax.set_title("Normal Distribution — Synthetic Dataset (μ=50, σ=10, n=1000)",
                 fontsize=12, pad=10)
    ax.set_xlabel("Value")
    ax.set_ylabel("Frequency")
    ax.legend()
    fig.tight_layout()
    fig.savefig(save_path, dpi=150)
    plt.close(fig)
    print(f"  Saved → {save_path}")


# Q2 — Z-score standardisation (manual)
def z_score(x, mean: float, std: float) -> float:
    """Compute Z-score: (x - mean) / std."""
    return (x - mean) / std


def standardise(data) -> list:
    """Convert dataset to standard normal (mean≈0, std≈1) manually."""
    mu  = manual_mean(data)
    sig = manual_std(data)
    return [z_score(x, mu, sig) for x in data]


standardised = standardise(dataset)
z_mean = manual_mean(standardised)
z_std  = manual_std(standardised)


# Q3 — Descriptive stats + outlier detection via Z-score
student_marks = [
    45, 50, 55, 60, 62, 65, 68, 70, 72, 74,
    75, 76, 78, 80, 82, 85, 88, 90, 95, 20,   # 20 is a low outlier
    99, 15, 100, 58, 63                         # 15 is also an outlier
]


def descriptive_stats(data) -> dict:
    n      = len(data)
    mu     = manual_mean(data)
    sd     = sorted(data)
    mid    = n // 2
    median = (sd[mid - 1] + sd[mid]) / 2 if n % 2 == 0 else sd[mid]
    var    = manual_variance(data)
    sigma  = manual_std(data)
    return {"n": n, "mean": mu, "median": median, "variance": var, "std_dev": sigma}


def find_outliers(data, threshold: float = 2.0) -> list:
    """Return (value, z) pairs where |z| > threshold."""
    mu    = manual_mean(data)
    sigma = manual_std(data)
    return [(x, round(z_score(x, mu, sigma), 3))
            for x in data if abs(z_score(x, mu, sigma)) > threshold]


desc     = descriptive_stats(student_marks)
outliers = find_outliers(student_marks, threshold=2.0)


# Q4 — One-sample Z-test (manual)
def one_sample_z_test(data, mu_0: float, alpha: float = 0.05) -> dict:
    """
    H0: population mean = mu_0
    H1: population mean != mu_0  (two-tailed)

    Z = (x_bar - mu_0) / (sigma / sqrt(n))
    Critical value at alpha=0.05 (two-tailed) ≈ 1.96
    """
    n      = len(data)
    x_bar  = manual_mean(data)
    sigma  = manual_std(data)
    z_stat = (x_bar - mu_0) / (sigma / math.sqrt(n))
    critical_value = 1.96   # alpha=0.05, two-tailed

    reject = abs(z_stat) > critical_value
    conclusion = (
        f"Reject H0: mean != {mu_0} (|Z|={abs(z_stat):.4f} > {critical_value})"
        if reject else
        f"Fail to reject H0: mean = {mu_0} (|Z|={abs(z_stat):.4f} <= {critical_value})"
    )
    return {
        "x_bar": x_bar, "mu_0": mu_0, "n": n,
        "z_stat": z_stat, "critical_value": critical_value,
        "reject_H0": reject, "conclusion": conclusion,
    }


z_test_result = one_sample_z_test(student_marks, mu_0=70)


# Q5 — Simulate 1000 hypothesis tests under H0 true; estimate false positive rate
def simulate_false_positive_rate(n_sim: int = 1000, sample_size: int = 30,
                                  mu: float = 0.0, sigma: float = 1.0,
                                  alpha: float = 0.05) -> dict:
    """
    Draw samples from N(mu, sigma) where H0 is TRUE (mu_0 = mu).
    Count how often we incorrectly reject H0 → false positive rate.
    """
    np.random.seed(0)
    false_positives = 0
    critical_value  = 1.96

    for _ in range(n_sim):
        sample = np.random.normal(mu, sigma, sample_size)
        x_bar  = np.mean(sample)
        z_stat = (x_bar - mu) / (sigma / math.sqrt(sample_size))
        if abs(z_stat) > critical_value:
            false_positives += 1

    fpr = false_positives / n_sim
    return {
        "simulations": n_sim, "false_positives": false_positives,
        "false_positive_rate": fpr, "alpha": alpha,
        "observation": (
            f"FPR {fpr:.4f} ≈ alpha ({alpha}) — confirms Type I error rate matches significance level."
            if abs(fpr - alpha) < 0.02 else
            f"FPR {fpr:.4f} deviates slightly from alpha ({alpha}) due to simulation variance."
        ),
    }


sim_result = simulate_false_positive_rate()


# ─────────────────────────────────────────────
# PART B — Stretch (30%)
# ─────────────────────────────────────────────

def plot_normal_vs_standard(save_path="q_normal_vs_standard.png"):
    """Plot original Normal distribution vs its standardised version."""
    standardised_data = standardise(dataset)

    fig, axes = plt.subplots(1, 2, figsize=(12, 4))

    for ax, data, title, color in zip(
        axes,
        [dataset, standardised_data],
        ["Original Normal (μ=50, σ=10)", "Standardised Normal (μ≈0, σ≈1)"],
        ["#4f72c4", "#59b89a"],
    ):
        ax.hist(data, bins=40, color=color, edgecolor="white", linewidth=0.4, alpha=0.85)
        ax.axvline(manual_mean(data), color="#e04b4b", linewidth=1.8, linestyle="--",
                   label=f"Mean = {manual_mean(data):.2f}")
        ax.set_title(title, fontsize=11, pad=10)
        ax.set_xlabel("Value")
        ax.set_ylabel("Frequency")
        ax.legend(fontsize=9)

    fig.suptitle("Normal vs Standard Normal Distribution", fontsize=13, y=1.02)
    fig.tight_layout()
    fig.savefig(save_path, dpi=150, bbox_inches="tight")
    plt.close(fig)
    print(f"  Saved → {save_path}")


def two_group_comparison(group_a: list, group_b: list) -> dict:
    """Compare two groups: means, difference, and basic interpretation."""
    mean_a = manual_mean(group_a)
    mean_b = manual_mean(group_b)
    diff   = mean_a - mean_b
    return {
        "mean_A": mean_a, "mean_B": mean_b,
        "difference": diff,
        "interpretation": (
            f"Group A scores higher by {abs(diff):.2f} points."
            if diff > 0 else
            f"Group B scores higher by {abs(diff):.2f} points."
        ),
    }


group_a = [72, 75, 78, 80, 82, 85, 88, 70, 74, 76]
group_b = [60, 62, 65, 68, 70, 58, 63, 67, 71, 64]
group_comparison = two_group_comparison(group_a, group_b)


# ─────────────────────────────────────────────
# PART C — Interview Ready (20%)
# ─────────────────────────────────────────────

# Q2 — z_score function (standalone, applied on dataset)
# Already implemented above as z_score(x, mean, std)
# Applied example:
z_applied = [(round(x, 2), round(z_score(x, manual_mean(student_marks),
              manual_std(student_marks)), 3))
             for x in student_marks[:5]]


# ─────────────────────────────────────────────
# PART D — AI-Augmented Task (10%)
# (see day20_pm_ai_task.md for prompt & evaluation)
# ─────────────────────────────────────────────


# ─────────────────────────────────────────────
# DEMO / RUNNER
# ─────────────────────────────────────────────
if __name__ == "__main__":
    print("=" * 58)
    print("  Day 20 PM — Normal Distribution & Hypothesis Testing")
    print("=" * 58)

    print("\n── Part A Q1: Manual stats on normal dataset ──")
    print(f"  Mean     : {q1_mean:.4f}  (expected ≈ 50)")
    print(f"  Variance : {q1_var:.4f}  (expected ≈ 100)")
    print(f"  Std Dev  : {q1_std:.4f}  (expected ≈ 10)")
    plot_normal_histogram(dataset)

    print("\n── Part A Q2: Z-score standardisation ──")
    print(f"  Standardised mean   : {z_mean:.6f}  (should be ≈ 0)")
    print(f"  Standardised std    : {z_std:.6f}  (should be ≈ 1)")

    print("\n── Part A Q3: Descriptive stats + outliers ──")
    for k, v in desc.items():
        print(f"  {k:<12}: {v:.4f}" if isinstance(v, float) else f"  {k:<12}: {v}")
    print(f"  Outliers (|Z|>2) : {outliers}")

    print("\n── Part A Q4: One-Sample Z-Test (H0: mu=70) ──")
    for k, v in z_test_result.items():
        print(f"  {k:<18}: {v}")

    print("\n── Part A Q5: False Positive Rate Simulation ──")
    for k, v in sim_result.items():
        print(f"  {k:<24}: {v}")

    print("\n── Part B: Normal vs Standard Normal ──")
    plot_normal_vs_standard()
    print("\n  Two-Group Comparison:")
    for k, v in group_comparison.items():
        print(f"  {k:<16}: {v}")

    print("\n── Part C Q2: Z-score applied (first 5 marks) ──")
    for val, z in z_applied:
        print(f"  marks={val:<6} → Z = {z}")

    print("\n" + "=" * 58)
