#!/usr/bin/env python3
"""
Test script for Module 02: Aberrant Behaviors and Continuous Monitoring
Tests each exercise to ensure code executes without errors.
"""

import numpy as np
import pandas as pd
import matplotlib
matplotlib.use('Agg')  # Non-interactive backend for testing
import matplotlib.pyplot as plt
from sklearn.metrics import confusion_matrix, classification_report

print("=" * 70)
print("Testing Module 02: Aberrant Behaviors and Continuous Monitoring")
print("=" * 70)

# ============================================================================
# Exercise 1: Bayes' Rule
# ============================================================================
print("\n[Exercise 1] Bayes' Rule - Breathalyzer Test")
print("-" * 70)

prevalence = 1 / 1000  # 0.001
sensitivity = 1.0      # True positive rate
false_positive_rate = 0.05 # 5% of safe individuals are flagged
safe_rate = 1 - prevalence  # Probability of being safe

p_positive = sensitivity * prevalence + false_positive_rate * safe_rate
posterior_probability = (sensitivity * prevalence) / p_positive

print(f"Posterior probability of true threat if flagged: {posterior_probability:.4%}")
assert 0.01 < posterior_probability < 0.03, "Posterior probability should be around 2%"
print("✓ Exercise 1 passed")

# ============================================================================
# Exercise 2: Confusion Matrix
# ============================================================================
print("\n[Exercise 2] Build a Confusion Matrix from Simulated Predictions")
print("-" * 70)

np.random.seed(0)
y_true = np.random.choice([0, 1], size=100, p=[0.98, 0.02])
y_pred = y_true.copy()

# Inject some false positives and false negatives
y_pred[np.random.choice(np.where(y_true == 0)[0], 5, replace=False)] = 1
y_pred[np.random.choice(np.where(y_true == 1)[0], 1, replace=False)] = 0

cm = confusion_matrix(y_true, y_pred)
report = classification_report(y_true, y_pred, target_names=["Non-Threat", "Threat"])

print("Confusion Matrix:")
print(cm)
print("\nClassification Report:")
print(report)
assert cm.shape == (2, 2), "Confusion matrix should be 2x2"
print("✓ Exercise 2 passed")

# ============================================================================
# Exercise 3: Simulating a Vetting Tool at Scale
# ============================================================================
print("\n[Exercise 3] Simulating a Vetting Tool at Scale")
print("-" * 70)

N = 10000
prevalence = 0.005  # 0.5%
sensitivity = 0.80
false_positive_rate = 0.04
safe_rate = 1 - prevalence

np.random.seed(42)
threat_status = np.random.choice([0, 1], size=N, p=[1 - prevalence, prevalence])
num_threats = np.sum(threat_status)
num_safe = N - num_threats

test_results = np.zeros(N)
for i in range(N):
    if threat_status[i] == 1:
        test_results[i] = np.random.rand() < sensitivity
    else:
        test_results[i] = np.random.rand() < false_positive_rate

TP = np.sum((threat_status == 1) & (test_results == 1))
FP = np.sum((threat_status == 0) & (test_results == 1))
TN = np.sum((threat_status == 0) & (test_results == 0))
FN = np.sum((threat_status == 1) & (test_results == 0))

precision = TP / (TP + FP) if (TP + FP) > 0 else 0

print(f"True Positives: {TP}")
print(f"False Positives: {FP}")
print(f"True Negatives: {TN}")
print(f"False Negatives: {FN}")
print(f"Precision (P(threat | flagged)): {precision:.4%}")

assert TP + FP + TN + FN == N, "Total counts should equal population size"
print("✓ Exercise 3 passed")

# ============================================================================
# Exercise 4: Threshold Tuning (Implementation needed)
# ============================================================================
print("\n[Exercise 4] Threshold Tuning - When Does a Flag Make Sense?")
print("-" * 70)

np.random.seed(1)
scores = np.random.rand(1000)
labels = (scores > 0.95).astype(int)

thresholds = np.linspace(0.1, 0.9, 20)
fpr_list = []
fnr_list = []

for threshold in thresholds:
    predictions = (scores > threshold).astype(int)
    cm = confusion_matrix(labels, predictions)

    if cm.shape == (2, 2):
        tn, fp, fn, tp = cm.ravel()
    else:
        # Handle cases where only one class is predicted
        if cm.shape == (1, 1):
            if predictions[0] == 0:  # All negatives
                tn = cm[0, 0]
                fp = 0
                fn = len(labels[labels == 1])
                tp = 0
            else:  # All positives
                tn = 0
                fp = cm[0, 0]
                fn = 0
                tp = len(labels[labels == 1])
        else:
            continue

    fpr = fp / (fp + tn) if (fp + tn) > 0 else 0
    fnr = fn / (fn + tp) if (fn + tp) > 0 else 0

    fpr_list.append(fpr)
    fnr_list.append(fnr)

plt.figure(figsize=(8, 5))
plt.plot(thresholds, fpr_list, label='False Positive Rate', marker='o')
plt.plot(thresholds, fnr_list, label='False Negative Rate', marker='s')
plt.xlabel('Threshold')
plt.ylabel('Rate')
plt.title('Threshold vs. FPR and FNR')
plt.legend()
plt.grid(True)
plt.savefig('/Users/cspirito/workspace/centrus-training/Day_1/test_threshold_tuning.png')
plt.close()

print(f"Tested {len(thresholds)} thresholds")
print(f"FPR range: {min(fpr_list):.3f} to {max(fpr_list):.3f}")
print(f"FNR range: {min(fnr_list):.3f} to {max(fnr_list):.3f}")
print("✓ Exercise 4 passed (implementation added)")

# ============================================================================
# Exercise 5: Optimize for Cost (Implementation needed)
# ============================================================================
print("\n[Exercise 5] Optimize for Cost - Not Just Accuracy")
print("-" * 70)

cost_fn = 100000  # Cost of false negative
cost_fp = 1000    # Cost of false positive

thresholds = np.linspace(0, 1, 50)
costs = []

for threshold in thresholds:
    predictions = (scores > threshold).astype(int)
    cm = confusion_matrix(labels, predictions)

    if cm.shape == (2, 2):
        tn, fp, fn, tp = cm.ravel()
    else:
        if cm.shape == (1, 1):
            if predictions[0] == 0:
                tn = cm[0, 0]
                fp = 0
                fn = len(labels[labels == 1])
                tp = 0
            else:
                tn = 0
                fp = cm[0, 0]
                fn = 0
                tp = len(labels[labels == 1])
        else:
            continue

    total_cost = (fn * cost_fn) + (fp * cost_fp)
    costs.append(total_cost)

min_cost_idx = np.argmin(costs)
optimal_threshold = thresholds[min_cost_idx]
min_cost = costs[min_cost_idx]

plt.figure(figsize=(8, 5))
plt.plot(thresholds[:len(costs)], costs, marker='o')
plt.axvline(optimal_threshold, color='red', linestyle='--', label=f'Optimal: {optimal_threshold:.2f}')
plt.xlabel('Threshold')
plt.ylabel('Total Cost ($)')
plt.title('Threshold vs. Total Cost')
plt.legend()
plt.grid(True)
plt.savefig('/Users/cspirito/workspace/centrus-training/Day_1/test_cost_optimization.png')
plt.close()

print(f"Optimal threshold: {optimal_threshold:.3f}")
print(f"Minimum cost: ${min_cost:,.0f}")
print("✓ Exercise 5 passed (implementation added)")

# ============================================================================
# Synthetic Population Exercise
# ============================================================================
print("\n[Exercise] Create a Synthetic Screening Population")
print("-" * 70)

np.random.seed(42)
N = 100
population = pd.DataFrame({
    'id': [f'EMP_{i+1:03}' for i in range(N)],
    'credit_score': np.random.normal(700, 50, size=N).astype(int),
    'travel_frequency': np.random.poisson(2, size=N),
    'psych_eval_score': np.random.normal(50, 10, size=N).round(1)
})

population['risk_label'] = 0
high_risk_indices = np.random.choice(population.index, size=5, replace=False)
population.loc[high_risk_indices, 'risk_label'] = 1
population.loc[high_risk_indices, 'credit_score'] = np.random.randint(450, 580, size=5)
population.loc[high_risk_indices, 'psych_eval_score'] = np.random.uniform(20, 35, size=5).round(1)
population.loc[high_risk_indices, 'travel_frequency'] = np.random.poisson(10, size=5)

print(f"Population size: {len(population)}")
print(f"High-risk individuals: {population['risk_label'].sum()}")
print("\nHigh-risk profiles:")
print(population[population['risk_label'] == 1][['id', 'credit_score', 'psych_eval_score', 'travel_frequency']])

assert len(population) == 100, "Population should have 100 individuals"
assert population['risk_label'].sum() == 5, "Should have 5 high-risk individuals"
print("✓ Synthetic Population exercise passed")

# ============================================================================
# Example 2: Insider Adversaries
# ============================================================================
print("\n[Example 2] Insider Adversaries Amongst Vetted Workers")
print("-" * 70)

population_size = 1_000_000
prevalence = 0.0001
true_positive_rate = 0.99
true_negative_rate = 0.99

num_adversaries = int(population_size * prevalence)
num_trustworthy = population_size - num_adversaries

true_positives = int(num_adversaries * true_positive_rate)
false_negatives = num_adversaries - true_positives

true_negatives = int(num_trustworthy * true_negative_rate)
false_positives = num_trustworthy - true_negatives

total_alarms = true_positives + false_positives

if total_alarms > 0:
    prob_actual_threat = true_positives / total_alarms
else:
    prob_actual_threat = 0

print(f"Total population: {population_size:,}")
print(f"Insider adversaries: {num_adversaries}")
print(f"True Positives: {true_positives}")
print(f"False Positives: {false_positives}")
print(f"Total Alarms: {total_alarms}")
print(f"Chance alarm is correct: {prob_actual_threat:.2%}")

assert prob_actual_threat < 0.02, "Probability should be very low (around 1%)"
print("✓ Example 2 passed")

# ============================================================================
# Behavioral Observables Generator
# ============================================================================
print("\n[Exercise] Behavioral Observables Generator")
print("-" * 70)

import random

behavior_catalog = {
    "Life Indicators": [
        "Employee reports a sudden family crisis impacting work hours",
        "Extended absences requested without clear justification"
    ],
    "Workplace Indicators": [
        "Avoids team meetings and group assignments",
        "Repeated violations of equipment check-in procedures"
    ],
    "IT/Technical Indicators": [
        "Modifies control system scripts without approval",
        "Remote access attempted outside of allowed hours"
    ]
}

def generate_observables(n=5):
    entries = []
    for _ in range(n):
        category = random.choice(list(behavior_catalog.keys()))
        observable = random.choice(behavior_catalog[category])
        entries.append((observable, category))
    return entries

observables = generate_observables(6)
print(f"Generated {len(observables)} observables")
for obs, cat in observables[:3]:
    print(f"  - {cat}: {obs[:50]}...")

assert len(observables) == 6, "Should generate 6 observables"
print("✓ Behavioral Observables exercise passed")

# ============================================================================
# Summary
# ============================================================================
print("\n" + "=" * 70)
print("TESTING COMPLETE")
print("=" * 70)
print("✓ All exercises executed successfully")
print("\nNotes:")
print("  - Exercise 4 (Threshold Tuning): Implementation added and tested")
print("  - Exercise 5 (Cost Optimization): Implementation added and tested")
print("  - Interactive widgets (cell-32) require Jupyter environment")
print("\nGenerated test outputs:")
print("  - test_threshold_tuning.png")
print("  - test_cost_optimization.png")
