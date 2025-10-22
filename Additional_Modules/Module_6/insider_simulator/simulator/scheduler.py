# simulator/scheduler.py

import pandas as pd
import random
import yaml
from datetime import datetime, timedelta

# Load user profiles from YAML
def load_user_profiles(yaml_path="config/user_profiles.yaml"):
    with open(yaml_path, "r") as f:
        config = yaml.safe_load(f)
    return config["users"]

# Generate a timestamp within a window
def generate_time(base_date, start_hour, end_hour):
    hour = random.randint(start_hour, end_hour - 1)
    minute = random.randint(0, 59)
    return base_date.replace(hour=hour, minute=minute, second=0)

# Structured session generator
def generate_user_behaviors(start_date, end_date, yaml_path="config/user_profiles.yaml"):
    users = load_user_profiles(yaml_path)
    behavior_events = []
    all_days = [start_date + timedelta(days=i) for i in range((end_date - start_date).days + 1)]

    for day in all_days:
        for user_id, profile in users.items():
            if day.weekday() not in profile["weekdays"]:
                continue

            work_start, work_end = profile["work_hours"]
            probs = profile["base_probabilities"]
            role = profile["role"]

            if random.random() < probs.get("logon", 0.9):
                logon_time = generate_time(day, work_start, work_start + 1)
                behavior_events.append({
                    "timestamp": logon_time,
                    "user": user_id,
                    "action": "logon"
                })

                session_time = logon_time

                if random.random() < probs.get("file_access", 0.5):
                    session_time += timedelta(minutes=random.randint(15, 45))
                    behavior_events.append({
                        "timestamp": session_time,
                        "user": user_id,
                        "action": "file_access"
                    })

                if random.random() < probs.get("usb_insert", 0.05):
                    session_time += timedelta(minutes=random.randint(5, 10))
                    behavior_events.append({
                        "timestamp": session_time,
                        "user": user_id,
                        "action": "usb_insert"
                    })
                    session_time += timedelta(minutes=random.randint(1, 3))
                    behavior_events.append({
                        "timestamp": session_time,
                        "user": user_id,
                        "action": "usb_eject"
                    })

                if any(r in role.lower() for r in ["firmware", "developer", "engineer"]):
                    if random.random() < probs.get("firmware_test", 0.05):
                        session_time += timedelta(minutes=random.randint(30, 60))
                        behavior_events.append({
                            "timestamp": session_time,
                            "user": user_id,
                            "action": "firmware_test"
                        })

                # Email activity
                if random.random() < 0.8:
                    for _ in range(random.randint(1, 3)):
                        email_time = generate_time(day, work_start + 1, work_end - 1)
                        behavior_events.append({
                            "timestamp": email_time,
                            "user": user_id,
                            "action": random.choice(["email_send", "email_receive"])
                        })

                # Session end
                if random.random() < 0.95:
                    logoff_time = generate_time(day, work_end - 1, work_end + 1)
                    behavior_events.append({
                        "timestamp": logoff_time,
                        "user": user_id,
                        "action": "logoff"
                    })

    return pd.DataFrame(behavior_events).sort_values("timestamp").reset_index(drop=True)
