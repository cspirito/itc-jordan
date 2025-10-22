#!/usr/bin/env python3
"""
Test script for Module 03: Insider Threat Exploration
Tests each challenge to ensure code executes without errors.
"""

import pandas as pd
import numpy as np
import matplotlib
matplotlib.use('Agg')  # Non-interactive backend for testing
import matplotlib.pyplot as plt
import seaborn as sns
from datetime import datetime

print("=" * 70)
print("Testing Module 03: Insider Threat Exploration")
print("=" * 70)

# ============================================================================
# Setup: Load Data
# ============================================================================
print("\n[Setup] Loading Datasets")
print("-" * 70)

try:
    logon_df = pd.read_csv('Day_1/Module_3/logon.csv')
    device_df = pd.read_csv('Day_1/Module_3/device.csv')

    # Convert date fields
    logon_df['date'] = pd.to_datetime(logon_df['date'])
    device_df['date'] = pd.to_datetime(device_df['date'])

    print(f"✓ Loaded logon.csv: {len(logon_df):,} rows")
    print(f"✓ Loaded device.csv: {len(device_df):,} rows")
    print(f"  Columns in logon_df: {list(logon_df.columns)}")
    print(f"  Date range: {logon_df['date'].min()} to {logon_df['date'].max()}")
except Exception as e:
    print(f"✗ Error loading data: {e}")
    exit(1)

# ============================================================================
# Initial Analysis: Top Users by Logon Count
# ============================================================================
print("\n[Initial Analysis] Top 10 Users by Logon Count")
print("-" * 70)

logon_df['hour'] = logon_df['date'].dt.hour
logon_df['after_hours'] = (logon_df['hour'] < 8) | (logon_df['hour'] > 18)

user_summary = logon_df.groupby('user').agg(
    total_logons=('activity', 'count'),
    after_hours_logons=('after_hours', 'sum')
)
user_summary['after_hours_pct'] = (user_summary['after_hours_logons'] / user_summary['total_logons']) * 100
top_users = user_summary.sort_values(by='total_logons', ascending=False).head(10)

print(top_users)
assert len(top_users) == 10, "Should have 10 top users"
print("✓ Initial analysis passed")

# Visualization: Horizontal Bar Chart
plt.figure(figsize=(12, 6))
plt.barh(top_users.index, top_users['total_logons'], color='skyblue')
plt.title("Top 10 Users by Logon Count (with After-Hours %)")

for i, (user, row) in enumerate(top_users.iterrows()):
    plt.text(row['total_logons'] + 5, i, f"{row['after_hours_pct']:.1f}%", va='center')

plt.xlabel("Total Logons")
plt.gca().invert_yaxis()
plt.tight_layout()
plt.savefig('Day_1/test_module_03_top_users.png')
plt.close()
print("✓ Generated: test_module_03_top_users.png")

# ============================================================================
# Challenge 1.1.1: Analyzing and Visualizing Login Behavior Shifts
# ============================================================================
print("\n[Challenge 1.1.1] Analyzing and Visualizing Login Behavior Shifts")
print("-" * 70)

# Step 1: Create avg_logins_per_day
unique_days = logon_df['date'].dt.date.nunique()
top_users['avg_logins_per_day'] = top_users['total_logons'] / unique_days

print(f"Unique days in dataset: {unique_days}")
print(f"Average logins per day (top user): {top_users['avg_logins_per_day'].iloc[0]:.2f}")

# Step 2: Calculate mean and standard deviation
mean_avg_logins = top_users['avg_logins_per_day'].mean()
std_avg_logins = top_users['avg_logins_per_day'].std()

print(f"Mean avg_logins_per_day: {mean_avg_logins:.2f}")
print(f"Std dev: {std_avg_logins:.2f}")
print(f"Threshold (mean + 1 std): {mean_avg_logins + std_avg_logins:.2f}")

# Step 3: Identify anomalous users
top_users['anomalous'] = top_users['avg_logins_per_day'] > mean_avg_logins
num_anomalous = top_users['anomalous'].sum()

print(f"Anomalous users (above mean): {num_anomalous}")
print("\nAnomalous users:")
print(top_users[top_users['anomalous']][['total_logons', 'avg_logins_per_day']])

# Step 4: Create color mapping
colors = ['tomato' if is_anomalous else 'skyblue' for is_anomalous in top_users['anomalous']]

# Step 5: Create visualization
plt.figure(figsize=(12, 6))
plt.barh(top_users.index, top_users['total_logons'], color=colors)
plt.title("Top 10 Users by Logon Count (Highlighting Anomalous Activity)")

for i, (user, row) in enumerate(top_users.iterrows()):
    label = f"{row['after_hours_pct']:.1f}% | {row['avg_logins_per_day']:.1f}/day"
    plt.text(row['total_logons'] + 5, i, label, va='center')

plt.xlabel("Total Logons")
plt.gca().invert_yaxis()
plt.tight_layout()
plt.savefig('Day_1/test_module_03_challenge_1.png')
plt.close()

print("✓ Challenge 1.1.1 passed")
print("✓ Generated: test_module_03_challenge_1.png")

# ============================================================================
# Challenge 1.1.2: Estimate Session Lengths
# ============================================================================
print("\n[Challenge 1.1.2] Estimate Session Lengths")
print("-" * 70)

logon_pairs = logon_df.sort_values(['user', 'date']).copy()
logon_pairs['next_event'] = logon_pairs['activity'].shift(-1)
logon_pairs['next_time'] = logon_pairs['date'].shift(-1)

# Only keep rows where next event is Logoff and same user
valid_sessions = logon_pairs[
    (logon_pairs['activity'] == 'Logon') &
    (logon_pairs['next_event'] == 'Logoff') &
    (logon_pairs['user'] == logon_pairs['user'].shift(-1))
].copy()

valid_sessions['duration_hours'] = (valid_sessions['next_time'] - valid_sessions['date']).dt.total_seconds() / 3600

# Filter for long sessions (>12 hours)
long_sessions = valid_sessions[valid_sessions['duration_hours'] > 12]

print(f"Total valid sessions: {len(valid_sessions):,}")
print(f"Long sessions (>12 hours): {len(long_sessions):,}")
print(f"Longest session: {valid_sessions['duration_hours'].max():.2f} hours")
print("\nSample long sessions:")
print(long_sessions[['user', 'date', 'duration_hours']].head(10))

assert len(long_sessions) > 0, "Should have some long sessions"
print("✓ Challenge 1.1.2 passed")

# ============================================================================
# Challenge 1.1.3: Weekly Logon Heatmap
# ============================================================================
print("\n[Challenge 1.1.3] Weekly Logon Heatmap")
print("-" * 70)

logon_df['weekday'] = logon_df['date'].dt.day_name()
top10_users = logon_df['user'].value_counts().head(10).index
weekly_counts = logon_df[logon_df['user'].isin(top10_users)].groupby(['user', 'weekday']).size().unstack().fillna(0)

print(f"Heatmap shape: {weekly_counts.shape}")
print("\nWeekly counts preview:")
print(weekly_counts.head())

# Create heatmap
plt.figure(figsize=(10, 6))
sns.heatmap(weekly_counts, annot=True, fmt=".0f", cmap="YlGnBu")
plt.title("Logon Frequency by Weekday (Top 10 Users)")
plt.ylabel("User")
plt.xlabel("Day of Week")
plt.tight_layout()
plt.savefig('Day_1/test_module_03_challenge_3.png')
plt.close()

assert weekly_counts.shape[0] == 10, "Should have 10 users"
print("✓ Challenge 1.1.3 passed")
print("✓ Generated: test_module_03_challenge_3.png")

# ============================================================================
# Challenge 1.1.4: Detect Suspicious Logon Gaps
# ============================================================================
print("\n[Challenge 1.1.4] Detect Suspicious Logon Gaps")
print("-" * 70)

logon_df = logon_df.sort_values(['user', 'date'])
logon_df['prev_time'] = logon_df.groupby('user')['date'].shift(1)
logon_df['gap_hours'] = (logon_df['date'] - logon_df['prev_time']).dt.total_seconds() / 3600

user_stats = logon_df.groupby('user')['gap_hours'].agg(['mean', 'std']).rename(columns={'mean': 'avg_gap', 'std': 'std_gap'})
logon_df = logon_df.join(user_stats, on='user')
logon_df['is_outlier_gap'] = logon_df['gap_hours'] > (logon_df['avg_gap'] + 3 * logon_df['std_gap'])

outliers = logon_df[logon_df['is_outlier_gap']]

print(f"Total outlier gaps (>3 std dev): {len(outliers):,}")
print(f"Users with outlier gaps: {outliers['user'].nunique()}")
print("\nSample outlier gaps:")
print(outliers[['user', 'date', 'gap_hours', 'avg_gap', 'std_gap']].head(10))

assert len(outliers) > 0, "Should detect some outlier gaps"
print("✓ Challenge 1.1.4 passed")

# ============================================================================
# Challenge 1.1.5: Long Weekend Sessions
# ============================================================================
print("\n[Challenge 1.1.5] Long Weekend Sessions")
print("-" * 70)

logon_df['day'] = logon_df['date'].dt.day_name()
friday_logons = logon_df[(logon_df['activity'] == 'Logon') & (logon_df['day'] == 'Friday')].copy()

# Look ahead to next event
friday_logons['next_event'] = logon_df['activity'].shift(-1)
friday_logons['next_time'] = logon_df['date'].shift(-1)
friday_logons['next_day'] = friday_logons['next_time'].dt.day_name()

weekend_sessions = friday_logons[
    (friday_logons['next_event'] == 'Logoff') &
    (friday_logons['next_day'] == 'Saturday')
]

print(f"Total Friday logons: {len(friday_logons):,}")
print(f"Friday→Saturday sessions: {len(weekend_sessions):,}")
print(f"Users with weekend sessions: {weekend_sessions['user'].nunique()}")
print("\nSample weekend sessions:")
print(weekend_sessions[['user', 'date', 'next_time']].head(10))

# Users with repeated weekend activity
weekend_repeat_users = weekend_sessions['user'].value_counts()
print(f"\nUsers with multiple weekend sessions:")
print(weekend_repeat_users.head(10))

assert len(weekend_sessions) > 0, "Should find some weekend sessions"
print("✓ Challenge 1.1.5 passed")

# ============================================================================
# Summary
# ============================================================================
print("\n" + "=" * 70)
print("TESTING COMPLETE")
print("=" * 70)
print("✓ All challenges executed successfully")
print("\nDataset Statistics:")
print(f"  Total logon events: {len(logon_df):,}")
print(f"  Unique users: {logon_df['user'].nunique():,}")
print(f"  Date range: {logon_df['date'].min().date()} to {logon_df['date'].max().date()}")
print(f"  Unique days: {unique_days}")
print("\nKey Findings:")
print(f"  Valid sessions detected: {len(valid_sessions):,}")
print(f"  Long sessions (>12h): {len(long_sessions):,}")
print(f"  Outlier gaps detected: {len(outliers):,}")
print(f"  Weekend sessions: {len(weekend_sessions):,}")
print("\nGenerated test outputs:")
print("  - test_module_03_top_users.png")
print("  - test_module_03_challenge_1.png")
print("  - test_module_03_challenge_3.png")
