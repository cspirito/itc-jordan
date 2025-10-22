import json
import os
from log_generator import build_prompt, call_openai_for_logs, load_log_schemas
from write_logs import write_log_entries
from event_creator import load_employees

def load_event_register(path="data/scenario2/event_register.json"):
    with open(path, "r") as f:
        return json.load(f)

def get_user_profiles(usernames, employees):
    return [emp for emp in employees if emp["username"] in usernames]

def main():
    # Load required files
    employees = load_employees()
    event_register = load_event_register()
    log_schemas = load_log_schemas()

    # Process each event
    for event in event_register:
        print(f"🔍 Processing event {event['event_id']}: {event['event_type']}")

        participants = get_user_profiles(event["participants"], employees)
        event_type = event["event_type"]
        start_time = event["start_time"]
        end_time = event["end_time"]
        log_types = list(log_schemas.keys())  # optionally filter per event type if desired

        prompt = build_prompt(participants, event_type, start_time, end_time, log_types, log_schemas)
        log_entries = call_openai_for_logs(prompt)

        for log_type, entries in log_entries.items():
            if entries:
                print(f"✍️ Writing {len(entries)} entries to {log_type}_logs.csv")
                write_log_entries(log_type, entries)

        print(f"✅ Finished {event['event_id']}\n")

if __name__ == "__main__":
    main()
