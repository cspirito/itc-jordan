import json
import os
import random
from datetime import datetime, timedelta
from event_creator import load_employees, load_event_types, generate_event, append_event_to_register
from log_generator import build_prompt, call_openai_for_logs, load_log_schemas
from write_logs import write_log_entries

# Configuration
START_TIME = datetime.fromisoformat("2025-03-17T06:00:00")
END_TIME = datetime.fromisoformat("2025-03-28T22:00:00")
N_EVENTS = 100
MODE = "hybrid"  # Options: "sequential", "random", "hybrid"
BIAS = "uniform"  # Options: "early", "late", "uniform"

def random_datetime(start, end, bias="uniform"):
    delta = end - start
    if bias == "early":
        rand_minute = int(random.betavariate(2, 5) * delta.total_seconds() / 60)
    elif bias == "late":
        rand_minute = int(random.betavariate(5, 2) * delta.total_seconds() / 60)
    else:
        rand_minute = random.randint(0, int(delta.total_seconds() / 60))
    return start + timedelta(minutes=rand_minute)

def generate_time_window(current_time, mode, bias):
    if mode == "sequential":
        next_time = current_time + timedelta(hours=random.randint(1, 4))
        return next_time, next_time + timedelta(minutes=random.randint(30, 120))
    elif mode == "random":
        base = random_datetime(START_TIME, END_TIME, bias)
        return base, base + timedelta(minutes=random.randint(30, 120))
    else:  # hybrid
        chance = random.random()
        if chance < 0.7:
            next_time = current_time + timedelta(hours=random.randint(1, 3))
        else:
            next_time = random_datetime(START_TIME, END_TIME, bias)
        return next_time, next_time + timedelta(minutes=random.randint(30, 120))

def main():
    employees = load_employees()
    event_types = load_event_types()
    log_schemas = load_log_schemas()
    current_time = START_TIME

    for i in range(N_EVENTS):
        event_type = random.choice(event_types)
        participants = random.sample([e["username"] for e in employees], k=event_type["max_participants"])
        start_time, end_time = generate_time_window(current_time, MODE, BIAS)
        event_id = f"EVT-{1000+i:04d}"
        event = generate_event(event_type, participants, start_time, end_time, event_id)
        append_event_to_register(event)

        participant_profiles = [e for e in employees if e["username"] in participants]
        prompt = build_prompt(participant_profiles, event_type["event_type"], start_time.isoformat(), end_time.isoformat(), log_schemas.keys(), log_schemas)
        log_data = call_openai_for_logs(prompt)

        for log_type, entries in log_data.items():
            if entries:
                write_log_entries(log_type, entries)

        current_time = max(current_time, end_time)
        print(f"✅ Completed {event_id} | {event_type['event_type']}")

if __name__ == "__main__":
    main()
