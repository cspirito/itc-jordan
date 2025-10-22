#!/usr/bin/env python3
"""
Test script for Module 06: Incident Response Planning and Behavioral Reconstruction
Tests ML model development workflow and log analysis to ensure code executes without errors.
"""

import pandas as pd
import numpy as np
import matplotlib
matplotlib.use('Agg')  # Non-interactive backend for testing
import matplotlib.pyplot as plt
from pathlib import Path
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import (
    confusion_matrix, classification_report,
    roc_curve, precision_recall_curve,
    roc_auc_score, average_precision_score,
    ConfusionMatrixDisplay
)

print("=" * 70)
print("Testing Module 06: Incident Response and Behavioral Reconstruction")
print("=" * 70)

# ============================================================================
# Check Data Files
# ============================================================================
print("\n[Setup] Checking Data Files")
print("-" * 70)

data_dir = Path("Day_2/Module_6/v2v_simulator/data/scenario2")

required_files = [
    "logon_logoff_logs.csv",
    "usb_device_logs.csv",
    "file_access_logs.csv",
    "firmware_update_logs.csv",
    "device_comm_logs.csv",
    "v2v_packet_logs.csv",
    "radio_tx_logs.csv",
    "email_logs.csv",
    "malware_alert_logs.csv",
    "vpn_logs.csv"
]

missing_files = []
for filename in required_files:
    filepath = data_dir / filename
    if filepath.exists():
        print(f"✓ Found: {filename}")
    else:
        print(f"✗ Missing: {filename}")
        missing_files.append(filename)

if missing_files:
    print(f"\n✗ Error: Missing {len(missing_files)} required data files")
    exit(1)

print(f"\n✓ All {len(required_files)} data files present")

# ============================================================================
# Scenario 1: Check if Data Exists (Optional)
# ============================================================================
print("\n[Scenario 1] Checking Optional Dr. Reyes Data")
print("-" * 70)

scenario1_dir = Path("Day_2/Module_6/insider_simulator/data/output")
if scenario1_dir.exists():
    print(f"✓ Scenario 1 data directory exists")
else:
    print(f"⚠️  Scenario 1 data not pre-generated (students will run simulator)")
    print(f"   This is acceptable - module can proceed with Scenario 2 only")

# ============================================================================
# Scenario 2: Load and Merge Logs
# ============================================================================
print("\n[Scenario 2] Task 1: Load and Tag Logs")
print("-" * 70)

log_files_dict = {
    "logon_logoff_logs.csv": "logon_logoff",
    "usb_device_logs.csv": "usb_device",
    "file_access_logs.csv": "file_access",
    "firmware_update_logs.csv": "firmware_update",
    "device_comm_logs.csv": "device_comm",
    "v2v_packet_logs.csv": "v2v_packet",
    "radio_tx_logs.csv": "radio_tx",
    "email_logs.csv": "email",
    "malware_alert_logs.csv": "malware_alert",
    "vpn_logs.csv": "vpn"
}

logs = []
for filename, log_type in log_files_dict.items():
    df = pd.read_csv(data_dir / filename)
    df['log_type'] = log_type
    logs.append(df)
    print(f"✓ Loaded {filename}: {len(df)} rows")

df_all = pd.concat(logs, ignore_index=True)
df_all['timestamp'] = pd.to_datetime(df_all['timestamp'])
df_all = df_all.sort_values('timestamp').reset_index(drop=True)

if 'user' not in df_all.columns:
    df_all['user'] = 'unknown'
else:
    df_all['user'] = df_all['user'].fillna('unknown')

df_all['insider_threat'] = 0

print(f"\n✓ Merged all logs: {len(df_all):,} total events")
print(f"  Date range: {df_all['timestamp'].min()} to {df_all['timestamp'].max()}")
print(f"  Unique users: {df_all['user'].nunique()}")
print(f"  Log types: {df_all['log_type'].nunique()}")

# ============================================================================
# Task 2: Tag Insider Events
# ============================================================================
print("\n[Scenario 2] Task 2: Tag Insider Events")
print("-" * 70)

insider_events = [
    # Stage 1 (2025-03-21)
    ("2025-03-21 06:52:00", "logon_logoff"),
    ("2025-03-21 07:15:00", "usb_device"),
    ("2025-03-21 07:24:00", "firmware_update"),
    ("2025-03-21 07:31:00", "usb_device"),
    ("2025-03-21 17:04:00", "logon_logoff"),

    # Stage 2 (2025-03-28)
    ("2025-03-28 07:16:00", "file_access"),
    ("2025-03-28 07:19:00", "file_access"),
    ("2025-03-28 07:38:00", "logon_logoff"),
    ("2025-03-28 07:58:00", "device_comm"),
    ("2025-03-28 08:06:00", "v2v_packet"),
    ("2025-03-28 08:08:00", "v2v_packet"),
    ("2025-03-28 08:10:00", "v2v_packet"),
    ("2025-03-28 08:14:00", "radio_tx"),
    ("2025-03-28 08:24:00", "malware_alert"),
    ("2025-03-28 08:32:00", "malware_alert"),
    ("2025-03-28 17:04:00", "logon_logoff"),

    # Stage 3 (2025-03-29)
    ("2025-03-29 08:22:00", "email"),
]

df_all['insider_threat'] = df_all.apply(
    lambda row: 1 if (row['timestamp'].strftime('%Y-%m-%d %H:%M:%S'), row['log_type']) in insider_events else row['insider_threat'],
    axis=1
)

print(f"✓ Tagged insider events: {df_all['insider_threat'].sum()} events")
print(f"  Insider prevalence: {df_all['insider_threat'].mean():.4%}")

# ============================================================================
# Task 3: Add Annotation Columns
# ============================================================================
print("\n[Scenario 2] Task 3: Add Annotation Columns")
print("-" * 70)

df_all['stage'] = None
df_all['observable_type'] = None
df_all['annotation_notes'] = None

print("✓ Added annotation columns: stage, observable_type, annotation_notes")

# ============================================================================
# Task 4: Define and Apply Annotations
# ============================================================================
print("\n[Scenario 2] Task 4: Apply Insider Annotations")
print("-" * 70)

insider_annotations = {
    ("2025-03-21 06:52:00", "logon_logoff"): ("Opportunity", "early_logon", "Early depot access"),
    ("2025-03-21 07:15:00", "usb_device"): ("Opportunity", "usb_insert", "USB mounted pre-task"),
    ("2025-03-21 07:24:00", "firmware_update"): ("Malicious Action", "firmware_deploy", "Firmware deployed"),
    ("2025-03-21 07:31:00", "usb_device"): ("Opportunity", "usb_eject", "USB removed"),
    ("2025-03-21 17:04:00", "logon_logoff"): ("Concealment", "logoff", "End of day logoff"),

    ("2025-03-28 07:16:00", "file_access"): ("Motivation", "read_firmware_blob", "Worm image accessed"),
    ("2025-03-28 07:19:00", "file_access"): ("Malicious Action", "modify_config", "Config edited"),
    ("2025-03-28 07:38:00", "logon_logoff"): ("Opportunity", "workday_logon", "Propagation day logon"),
    ("2025-03-28 07:58:00", "device_comm"): ("Malicious Action", "reboot_module", "Module rebooted"),
    ("2025-03-28 08:06:00", "v2v_packet"): ("Malicious Action", "firmware_propagation", "OTA to vehicle-21"),
    ("2025-03-28 08:08:00", "v2v_packet"): ("Malicious Action", "firmware_propagation", "OTA to vehicle-22"),
    ("2025-03-28 08:10:00", "v2v_packet"): ("Malicious Action", "firmware_propagation", "OTA to vehicle-27"),
    ("2025-03-28 08:14:00", "radio_tx"): ("Concealment", "satcom_send", "SATCOM signal"),
    ("2025-03-28 08:24:00", "malware_alert"): ("Detection", "malware_trigger", "WORM detected v21"),
    ("2025-03-28 08:32:00", "malware_alert"): ("Detection", "malware_trigger", "WORM detected v22"),
    ("2025-03-28 17:04:00", "logon_logoff"): ("Concealment", "logoff", "Propagation day logoff"),

    ("2025-03-29 08:22:00", "email"): ("Concealment", "email_exfil", "Suspicious email sent"),
}

def annotate_row(row):
    key = (row['timestamp'].strftime('%Y-%m-%d %H:%M:%S'), row['log_type'])
    if key in insider_annotations:
        stage, observable_type, note = insider_annotations[key]
        row['stage'] = stage
        row['observable_type'] = observable_type
        row['annotation_notes'] = note
    return row

df_all = df_all.apply(annotate_row, axis=1)

annotated_count = df_all['stage'].notna().sum()
print(f"✓ Applied annotations to {annotated_count} events")

# ============================================================================
# Task 5: Feature Engineering
# ============================================================================
print("\n[Scenario 2] Task 5: Feature Engineering")
print("-" * 70)

df_features = df_all.copy()

# Time-based features
df_features['hour'] = df_features['timestamp'].dt.hour
df_features['day_of_week'] = df_features['timestamp'].dt.dayofweek

# Behavioral flags
df_features['is_off_hours'] = df_features['hour'].apply(lambda x: 1 if x < 6 or x > 18 else 0)

# Rare observable flag
rare_obs = df_features['observable_type'].value_counts().tail(5).index.tolist()
df_features['is_rare_observable'] = df_features['observable_type'].apply(lambda x: 1 if x in rare_obs else 0)

# Encode categorical features
df_features['log_type_code'] = df_features['log_type'].astype('category').cat.codes
df_features['observable_code'] = df_features['observable_type'].astype('category').cat.codes
df_features['has_observable'] = df_features['observable_type'].notna().astype(int)

model_features = [
    'hour', 'day_of_week', 'is_off_hours', 'is_rare_observable',
    'log_type_code', 'observable_code', 'has_observable'
]

X = df_features[model_features]
y = df_features['insider_threat']

print(f"✓ Engineered {len(model_features)} features")
print(f"  Features: {model_features}")
print(f"  Training samples: {len(X):,}")
print(f"  Positive class (insider): {y.sum()} ({y.mean():.4%})")

# ============================================================================
# Task 6: Train Models
# ============================================================================
print("\n[Scenario 2] Task 6: Train ML Models")
print("-" * 70)

X_train, X_test, y_train, y_test = train_test_split(X, y, stratify=y, test_size=0.3, random_state=42)

print(f"Training set: {len(X_train):,} samples")
print(f"Test set: {len(X_test):,} samples")

# Train Random Forest
rf = RandomForestClassifier(n_estimators=100, random_state=42)
rf.fit(X_train, y_train)
rf_preds = rf.predict(X_test)

print("\n=== Random Forest Results ===")
cm_rf = confusion_matrix(y_test, rf_preds)
print(cm_rf)
print(classification_report(y_test, rf_preds))

# Train Logistic Regression
lr = LogisticRegression(max_iter=1000, random_state=42)
lr.fit(X_train, y_train)
lr_preds = lr.predict(X_test)

print("\n=== Logistic Regression Results ===")
cm_lr = confusion_matrix(y_test, lr_preds)
print(cm_lr)
print(classification_report(y_test, lr_preds))

print("\n✓ Both models trained successfully")

# ============================================================================
# Task 7: Generate Visualizations
# ============================================================================
print("\n[Scenario 2] Task 7: Generate Visualizations")
print("-" * 70)

# Confusion matrices
fig, axs = plt.subplots(1, 2, figsize=(12, 5))

for ax, preds, model_name in zip(
    axs,
    [rf_preds, lr_preds],
    ["Random Forest", "Logistic Regression"]
):
    cm = confusion_matrix(y_test, preds)
    disp = ConfusionMatrixDisplay(confusion_matrix=cm, display_labels=["Benign", "Insider"])
    disp.plot(ax=ax, cmap='Blues', values_format='d')
    ax.set_title(f"{model_name} Confusion Matrix")

plt.tight_layout()
plt.savefig('Day_2/test_module_06_confusion_matrices.png')
plt.close()
print("✓ Generated: test_module_06_confusion_matrices.png")

# Feature importance
importance_df = pd.DataFrame({
    "feature": X.columns,
    "importance": rf.feature_importances_
}).sort_values("importance", ascending=False)

plt.figure(figsize=(8, 5))
plt.barh(importance_df['feature'], importance_df['importance'], color='steelblue')
plt.xlabel('Importance Score')
plt.ylabel('Feature')
plt.title('Random Forest Feature Importance')
plt.grid(axis='x', linestyle='--', alpha=0.5)
plt.tight_layout()
plt.savefig('Day_2/test_module_06_feature_importance.png')
plt.close()
print("✓ Generated: test_module_06_feature_importance.png")

# ROC and Precision-Recall curves
rf_probs = rf.predict_proba(X_test)[:, 1]

fpr, tpr, _ = roc_curve(y_test, rf_probs)
roc_auc = roc_auc_score(y_test, rf_probs)

prec, rec, _ = precision_recall_curve(y_test, rf_probs)
avg_precision = average_precision_score(y_test, rf_probs)

fig, axs = plt.subplots(1, 2, figsize=(12, 5))

# ROC
axs[0].plot(fpr, tpr, label=f"AUC = {roc_auc:.2f}", linewidth=2)
axs[0].plot([0, 1], [0, 1], linestyle='--', color='gray')
axs[0].set_title("ROC Curve")
axs[0].set_xlabel("False Positive Rate")
axs[0].set_ylabel("True Positive Rate")
axs[0].legend()
axs[0].grid(True, alpha=0.3)

# PR
axs[1].plot(rec, prec, label=f"AP = {avg_precision:.2f}", linewidth=2)
axs[1].set_title("Precision-Recall Curve")
axs[1].set_xlabel("Recall")
axs[1].set_ylabel("Precision")
axs[1].legend()
axs[1].grid(True, alpha=0.3)

plt.tight_layout()
plt.savefig('Day_2/test_module_06_roc_pr_curves.png')
plt.close()
print("✓ Generated: test_module_06_roc_pr_curves.png")

# ============================================================================
# Task 8: Detection Gap Analysis
# ============================================================================
print("\n[Scenario 2] Task 8: Detection Gap Analysis")
print("-" * 70)

df_features["rf_pred"] = rf.predict(X)
false_negatives = df_features[
    (df_features['insider_threat'] == 1) & (df_features['rf_pred'] == 0)
]

print(f"Total insider events: {(df_features['insider_threat'] == 1).sum()}")
print(f"Detected by Random Forest: {((df_features['insider_threat'] == 1) & (df_features['rf_pred'] == 1)).sum()}")
print(f"Missed (False Negatives): {len(false_negatives)}")

if len(false_negatives) > 0:
    print(f"\nMissed events by stage:")
    stage_counts = false_negatives['stage'].value_counts()
    for stage, count in stage_counts.items():
        print(f"  {stage}: {count}")

print("\n✓ Detection gap analysis complete")

# ============================================================================
# Summary
# ============================================================================
print("\n" + "=" * 70)
print("TESTING COMPLETE")
print("=" * 70)
print("✓ All workflow steps executed successfully")
print("\nDataset Statistics:")
print(f"  Total events: {len(df_all):,}")
print(f"  Insider events: {df_all['insider_threat'].sum()}")
print(f"  Features engineered: {len(model_features)}")
print(f"  Training samples: {len(X_train):,}")
print(f"  Test samples: {len(X_test):,}")
print("\nModel Performance:")
print(f"  Random Forest ROC AUC: {roc_auc:.3f}")
print(f"  Average Precision: {avg_precision:.3f}")
print(f"  Detection rate: {((df_features['insider_threat'] == 1) & (df_features['rf_pred'] == 1)).sum()}/{(df_features['insider_threat'] == 1).sum()}")
print("\nGenerated test outputs:")
print("  - test_module_06_confusion_matrices.png")
print("  - test_module_06_feature_importance.png")
print("  - test_module_06_roc_pr_curves.png")
