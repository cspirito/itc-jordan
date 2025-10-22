#!/usr/bin/env python3
"""
Test script for Module 04: Applying Human Reliability Programs
Tests all sections to ensure code executes without errors.
"""

import pandas as pd
import numpy as np
import matplotlib
matplotlib.use('Agg')  # Non-interactive backend
import matplotlib.pyplot as plt
import seaborn as sns
from datetime import datetime
from urllib.parse import urlparse
import base64
import re

print("=" * 70)
print("Testing Module 04: Applying Human Reliability Programs")
print("=" * 70)

# ============================================================================
# Setup: Load Datasets
# ============================================================================
print("\n[Setup] Loading Datasets")
print("-" * 70)

try:
    logon_df = pd.read_csv('Day_1/Module_4/logon.csv')
    device_df = pd.read_csv('Day_1/Module_4/device.csv', parse_dates=['date'])
    http_df = pd.read_csv('Day_1/Module_4/http.csv', parse_dates=['date'])
    psychometric_df = pd.read_csv('Day_1/Module_4/psychometric.csv')

    print(f"✓ Loaded logon.csv: {len(logon_df):,} rows")
    print(f"✓ Loaded device.csv: {len(device_df):,} rows")
    print(f"✓ Loaded http.csv: {len(http_df):,} rows")
    print(f"✓ Loaded psychometric.csv: {len(psychometric_df):,} rows")
except Exception as e:
    print(f"✗ Error loading data: {e}")
    exit(1)

# ============================================================================
# Section 3: Psychometric Profiling
# ============================================================================
print("\n[Section 3] Psychometric Profiling")
print("-" * 70)

# Define thresholds
LOW_CONSCIENTIOUSNESS_THRESHOLD = 25
HIGH_NEUROTICISM_THRESHOLD = 40
HIGH_AGREEABLENESS_THRESHOLD = 40

# Create risk flags
psychometric_df['low_conscientiousness'] = psychometric_df['C'] < LOW_CONSCIENTIOUSNESS_THRESHOLD
psychometric_df['high_neuroticism'] = psychometric_df['N'] > HIGH_NEUROTICISM_THRESHOLD
psychometric_df['high_agreeableness'] = psychometric_df['A'] > HIGH_AGREEABLENESS_THRESHOLD

# Create least flagged category
psychometric_df['least_flagged'] = (
    (psychometric_df['C'] >= LOW_CONSCIENTIOUSNESS_THRESHOLD) &
    (psychometric_df['N'] <= HIGH_NEUROTICISM_THRESHOLD) &
    (psychometric_df['A'] <= HIGH_AGREEABLENESS_THRESHOLD)
)

# Overall psychological risk flag
psychometric_df['psychological_risk'] = (
    psychometric_df['low_conscientiousness'] |
    psychometric_df['high_agreeableness']
)

psychometric_df_high_risk = psychometric_df[psychometric_df['psychological_risk'] == True]

print(f"Total users: {len(psychometric_df)}")
print(f"High-risk cohort size: {len(psychometric_df_high_risk)}")
print(f"Percentage at risk: {len(psychometric_df_high_risk)/len(psychometric_df)*100:.1f}%")

# Visualization
plt.figure(figsize=(10, 5))
plt.subplot(1, 2, 1)
plt.hist(psychometric_df['C'], bins=10, color='skyblue', edgecolor='black')
plt.axvline(LOW_CONSCIENTIOUSNESS_THRESHOLD, color='red', linestyle='dashed', linewidth=2)
plt.title('Conscientiousness Distribution')
plt.xlabel('Conscientiousness (C)')
plt.ylabel('Number of Users')

plt.subplot(1, 2, 2)
plt.hist(psychometric_df['N'], bins=10, color='salmon', edgecolor='black')
plt.axvline(HIGH_NEUROTICISM_THRESHOLD, color='red', linestyle='dashed', linewidth=2)
plt.title('Neuroticism Distribution')
plt.xlabel('Neuroticism (N)')
plt.ylabel('Number of Users')

plt.tight_layout()
plt.savefig('Day_1/test_module_04_psychometric.png')
plt.close()

print("✓ Section 3 passed")
print("✓ Generated: test_module_04_psychometric.png")

# ============================================================================
# Section 4: HTTP Activity Analysis
# ============================================================================
print("\n[Section 4] HTTP Activity Analysis")
print("-" * 70)

# Enrich with time-based features
http_df['hour'] = http_df['date'].dt.hour
http_df['day_of_week'] = http_df['date'].dt.day_name()
http_df['domain'] = http_df['url'].str.extract(r'https?://([^/]+)')

# Tag suspicious activity
suspicious_keywords = [
    'secure', 'leak', 'encrypt', 'anonymous', 'hide', 'darkweb', 'questions',
    'steg', 'upload', 'cloud', 'fileshare', 'exfil', 'giga', 'mega', 'stackexchange'
]
http_df['suspicious_flag'] = http_df['url'].str.contains('|'.join(suspicious_keywords), case=False, na=False)

suspicious_count = http_df['suspicious_flag'].sum()
print(f"Total HTTP requests: {len(http_df):,}")
print(f"Suspicious requests: {suspicious_count:,} ({suspicious_count/len(http_df)*100:.2f}%)")

# Base64 detection
def is_base64(encoded_string):
    try:
        missing_padding = len(encoded_string) % 4
        if missing_padding:
            encoded_string += '=' * (4 - missing_padding)
        decoded_text = base64.b64decode(encoded_string, validate=True)
        decoded_text.decode('utf-8')
        if len(decoded_text) == 0:
            return False
        return True
    except (base64.binascii.Error, UnicodeDecodeError):
        return False

http_df['is_base64'] = http_df['url'].apply(lambda x: urlparse(x).path.lstrip('/')).apply(is_base64)
http_base64_df = http_df[http_df['is_base64'] == True]

print(f"Base64 encoded payloads detected: {len(http_base64_df)}")

# Extract payloads
http_df['extracted_payload'] = http_df['url'].apply(lambda x: urlparse(x).path.lstrip('/'))

# Sessionize
http_df = http_df.sort_values(['user', 'date'])
http_df['time_since_last_event'] = http_df.groupby('user')['date'].diff().dt.total_seconds() / 60
http_df['new_session'] = (http_df['time_since_last_event'] > 30) | (http_df['time_since_last_event'].isnull())
http_df['session_id'] = http_df.groupby('user')['new_session'].cumsum()

print(f"Total sessions identified: {http_df['session_id'].max()}")

# User suspicious counts
user_suspicious_counts = http_df.groupby('user')['suspicious_flag'].sum().reset_index()
user_suspicious_counts = user_suspicious_counts.rename(columns={'suspicious_flag': 'suspicious_visit_count'})
top_suspicious_users = user_suspicious_counts.sort_values(by='suspicious_visit_count', ascending=False).head(5)

print("\nTop 5 users by suspicious HTTP activity:")
print(top_suspicious_users)

print("✓ Section 4 passed")

# ============================================================================
# Section 5: Device and Logon Event Analysis
# ============================================================================
print("\n[Section 5] Device and Logon Event Analysis")
print("-" * 70)

# Sort device events
device_df = device_df.sort_values(['user', 'date']).reset_index(drop=True)

# Calculate daily device usage
device_df['day'] = device_df['date'].dt.date
daily_device_usage = device_df.groupby(['user', 'day']).size().reset_index(name='device_events')
user_avg_usage = daily_device_usage.groupby('user')['device_events'].mean().reset_index()
user_avg_usage = user_avg_usage.rename(columns={'device_events': 'avg_device_events'})

# Identify deviations
daily_device_usage = daily_device_usage.merge(user_avg_usage, on='user')
daily_device_usage['deviation'] = daily_device_usage['device_events'] - daily_device_usage['avg_device_events']
daily_device_usage['significant_deviation'] = daily_device_usage['device_events'] > (1.5 * daily_device_usage['avg_device_events'])

significant_deviations = daily_device_usage[daily_device_usage['significant_deviation']].shape[0]
print(f"Significant device usage deviations: {significant_deviations}")

# Visualization
top_deviations = daily_device_usage.sort_values(by='deviation', ascending=False).head(10)
plt.figure(figsize=(12, 6))
plt.barh(top_deviations['user'] + ' (' + top_deviations['day'].astype(str) + ')',
         top_deviations['deviation'],
         color='salmon')
plt.title('Top 10 Device Usage Deviations')
plt.xlabel('Deviation from Average Usage')
plt.ylabel('User (Day)')
plt.gca().invert_yaxis()
plt.tight_layout()
plt.savefig('Day_1/test_module_04_device_deviations.png')
plt.close()
print("✓ Generated: test_module_04_device_deviations.png")

# Track fast cycles
device_df['next_activity'] = device_df.groupby('user')['activity'].shift(-1)
device_df['next_time'] = device_df.groupby('user')['date'].shift(-1)
device_df['time_diff_minutes'] = (device_df['next_time'] - device_df['date']).dt.total_seconds() / 60

device_df['fast_cycle'] = (
    (device_df['activity'] == 'Insert') &
    (device_df['next_activity'] == 'Remove') &
    (device_df['time_diff_minutes'] <= 1)
)

fast_cycle_counts = device_df[device_df['fast_cycle']].groupby('user').size().reset_index(name='fast_cycles_count')
user_fast_cycle_counts = device_df[device_df['fast_cycle']].groupby('user').size().reset_index(name='total_fast_cycles')

print(f"Users with fast cycles: {len(fast_cycle_counts)}")
print(f"Total fast cycles detected: {fast_cycle_counts['fast_cycles_count'].sum()}")

# Visualization
top_20_users = user_fast_cycle_counts.sort_values(by='total_fast_cycles', ascending=False).head(20)
plt.figure(figsize=(14, 8))
plt.barh(top_20_users['user'], top_20_users['total_fast_cycles'], color='green')
plt.title('Top 20 Users by Total Fast Insert-Remove Cycles')
plt.xlabel('Total Fast Cycles')
plt.ylabel('User')
plt.tight_layout()
plt.savefig('Day_1/test_module_04_fast_cycles.png')
plt.close()
print("✓ Generated: test_module_04_fast_cycles.png")

print("✓ Section 5 passed")

# ============================================================================
# Section 6: Cross-Analysis and Risk Scoring
# ============================================================================
print("\n[Section 6] Cross-Analysis and Risk Scoring")
print("-" * 70)

# Merge psychometric with fast cycle counts
merged_risk_data = psychometric_df.merge(user_fast_cycle_counts, left_on='user_id', right_on='user', how='inner')

# Calculate risk scores
merged_risk_data['psychological_risk_score'] = (
    merged_risk_data['low_conscientiousness'].astype(int) * 2 +
    merged_risk_data['high_neuroticism'].astype(int) * 2 +
    merged_risk_data['high_agreeableness'].astype(int) * 1
)
merged_risk_data['behavioral_risk_score'] = merged_risk_data['total_fast_cycles'] / merged_risk_data['total_fast_cycles'].max() * 5
merged_risk_data['cumulative_risk_score'] = (
    merged_risk_data['psychological_risk_score'] + merged_risk_data['behavioral_risk_score']
)

# Rank users
merged_risk_data = merged_risk_data.sort_values(by='cumulative_risk_score', ascending=False)

print(f"Users with combined risk scores: {len(merged_risk_data)}")
print("\nTop 5 highest risk users:")
print(merged_risk_data[['user_id', 'employee_name', 'cumulative_risk_score', 'psychological_risk_score', 'behavioral_risk_score']].head())

print("✓ Section 6 passed")

# ============================================================================
# Section 7: User Report Function
# ============================================================================
print("\n[Section 7] User Report Function")
print("-" * 70)

def generate_user_report(user_id):
    user_data = psychometric_df[psychometric_df['user_id'] == user_id]

    if user_data.empty:
        return f"No data found for user_id: {user_id}"

    report = []
    report.append("=== User Report ===")
    report.append(f"Employee Name: {user_data.iloc[0]['employee_name']}")
    report.append(f"User ID: {user_id}")
    report.append("\n--- Psychometric Profile ---")
    report.append(f"Openness (O): {user_data.iloc[0]['O']}")
    report.append(f"Conscientiousness (C): {user_data.iloc[0]['C']}")
    report.append(f"Extraversion (E): {user_data.iloc[0]['E']}")
    report.append(f"Agreeableness (A): {user_data.iloc[0]['A']}")
    report.append(f"Neuroticism (N): {user_data.iloc[0]['N']}")
    report.append(f"Psychological Risk: {user_data.iloc[0]['psychological_risk']}")

    user_fast_cycles = fast_cycle_counts[fast_cycle_counts['user'] == user_id]
    report.append("\n--- Device Activity ---")
    if not user_fast_cycles.empty:
        report.append(f"Total Fast Cycles: {user_fast_cycles.iloc[0]['fast_cycles_count']}")
    else:
        report.append("No fast cycles detected.")

    user_http_activity = http_df[http_df['user'] == user_id]
    suspicious_http_count = user_http_activity['suspicious_flag'].sum()
    report.append("\n--- HTTP Activity ---")
    report.append(f"Total HTTP Requests: {len(user_http_activity)}")
    report.append(f"Suspicious HTTP Requests: {suspicious_http_count}")
    report.append("\n=== End of Report ===")

    return "\n".join(report)

# Test the function
test_user = "ONS0995"
report = generate_user_report(test_user)
print(f"Testing user report for {test_user}:")
print(report)

print("✓ Section 7 passed")

# ============================================================================
# Section 8: Session Timeline Analysis
# ============================================================================
print("\n[Section 8] Session Timeline Analysis")
print("-" * 70)

# Convert logon date to datetime
logon_df['date'] = pd.to_datetime(logon_df['date'])
logon_df = logon_df.sort_values(by=['user', 'date']).reset_index(drop=True)

# Build sessions
session_records = []
for user, group in logon_df.groupby('user'):
    current_logon_time = None
    current_logon_pc = None

    for idx, row in group.iterrows():
        activity = row['activity']
        event_time = row['date']
        pc = row['pc']

        if activity == 'Logon':
            if current_logon_time is not None:
                session_records.append({
                    'user': user,
                    'logon_time': current_logon_time,
                    'logoff_time': event_time,
                    'logon_pc': current_logon_pc,
                    'logoff_pc': pc
                })
            current_logon_time = event_time
            current_logon_pc = pc

        elif activity == 'Logoff':
            if current_logon_time is not None:
                session_records.append({
                    'user': user,
                    'logon_time': current_logon_time,
                    'logoff_time': event_time,
                    'logon_pc': current_logon_pc,
                    'logoff_pc': pc
                })
                current_logon_time = None
                current_logon_pc = None

sessions = pd.DataFrame(session_records)
sessions['logon_time'] = pd.to_datetime(sessions['logon_time'])
sessions['logoff_time'] = pd.to_datetime(sessions['logoff_time'])

# Filter valid sessions
sessions = sessions[sessions['logon_time'] <= sessions['logoff_time']]

print(f"Total valid sessions created: {len(sessions)}")

# Mark suspicious sessions based on HTTP activity
sessions['suspicious'] = False
sessions['suspicious_url'] = None

http_suspicious = http_base64_df
for user, group in http_suspicious.groupby('user'):
    user_sessions = sessions[sessions['user'] == user]

    for index, row in group.iterrows():
        http_time = row['date']
        for session_idx, session_row in user_sessions.iterrows():
            if session_row['logon_time'] <= http_time <= session_row['logoff_time']:
                sessions.loc[session_idx, 'suspicious_url'] = row['url']
                sessions.loc[session_idx, 'suspicious'] = True

http_suspicious_sessions = sessions[sessions['suspicious'] == True].copy()

print(f"Suspicious sessions identified: {len(http_suspicious_sessions)}")

# Add device activity to suspicious sessions
http_suspicious_sessions['device_insert_activity'] = None
http_suspicious_sessions['device_remove_activity'] = None

for index, session_row in http_suspicious_sessions.iterrows():
    user = session_row['user']
    logon_time = session_row['logon_time']
    logoff_time = session_row['logoff_time']

    user_device_activities = device_df[device_df['user'] == user]
    session_device_activities = user_device_activities[
        (user_device_activities['date'] >= logon_time) &
        (user_device_activities['date'] <= logoff_time)
    ]

    insert_times = session_device_activities[
        session_device_activities['activity'] == 'Insert'
    ]['date'].tolist()

    remove_times = session_device_activities[
        session_device_activities['activity'] == 'Remove'
    ]['date'].tolist()

    if insert_times:
        http_suspicious_sessions.loc[index, 'device_insert_activity'] = insert_times[0]

    if remove_times:
        http_suspicious_sessions.loc[index, 'device_remove_activity'] = remove_times[0]

print(f"Sessions with device activity: {http_suspicious_sessions['device_insert_activity'].notna().sum()}")

print("✓ Section 8 passed")

# ============================================================================
# Summary
# ============================================================================
print("\n" + "=" * 70)
print("TESTING COMPLETE")
print("=" * 70)
print("✓ All sections executed successfully")
print("\nKey Statistics:")
print(f"  Psychometric high-risk users: {len(psychometric_df_high_risk)}")
print(f"  Suspicious HTTP requests: {suspicious_count:,}")
print(f"  Base64 encoded payloads: {len(http_base64_df)}")
print(f"  Fast device cycles: {fast_cycle_counts['fast_cycles_count'].sum()}")
print(f"  Valid sessions: {len(sessions)}")
print(f"  Suspicious sessions: {len(http_suspicious_sessions)}")
print("\nGenerated test outputs:")
print("  - test_module_04_psychometric.png")
print("  - test_module_04_device_deviations.png")
print("  - test_module_04_fast_cycles.png")
