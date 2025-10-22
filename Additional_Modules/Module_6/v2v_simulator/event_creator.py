import random
import json
from datetime import datetime, timedelta

def load_employees(path="data/scenario2/employees.json"):
    with open(path, "r") as f:
        return json.load(f)

def load_event_types(path="schemas/event_types.json"):
    with open(path, "r") as f:
        return json.load(f)

def generate_event(event_type, participants, start_time, end_time, event_id):
    return {
        "event_id": event_id,
        "event_type": event_type["event_type"],
        "participants": participants,
        "start_time": start_time.isoformat(),
        "end_time": end_time.isoformat(),
        "notes": f"Generated event for {event_type['event_type']}"
    }

def generate_random_event(employees, event_types, event_id_seed=100):
    event = random.choice(event_types)
    participants = random.sample([e["username"] for e in employees], k=event["max_participants"])
    base_day = datetime(2025, 3, 20)
    start_hour = random.randint(6, 12)
    duration = random.choice([60, 90, 120])
    start_time = base_day.replace(hour=start_hour, minute=0)
    end_time = start_time + timedelta(minutes=duration)
    return generate_event(event, participants, start_time, end_time, f"EVT-{event_id_seed:04d}")

def append_event_to_register(event, path="data/scenario2/event_register.json"):
    try:
        with open(path, "r") as f:
            register = json.load(f)
    except FileNotFoundError:
        register = []
    register.append(event)
    with open(path, "w") as f:
        json.dump(register, f, indent=2)
