import os
import json
import shutil
from datetime import datetime
from ai_generate_events import generate_ai_events
from run_event_batch import main as run_batch

REGISTER_PATH = "data/scenario2/event_register.json"
PROCESSED_PATH = "data/scenario2/event_register_processed.json"
CANDIDATES_PATH = "data/scenario2/event_candidates.json"

def get_next_evt_id_start():
    if os.path.exists(PROCESSED_PATH):
        with open(PROCESSED_PATH, "r") as f:
            processed = json.load(f)
        ids = [int(e["event_id"].split("-")[1]) for e in processed if e.get("event_id")]
        return max(ids) + 1 if ids else 1000
    return 1000

def assign_event_ids(events, start_id):
    for i, event in enumerate(events):
        event["event_id"] = f"EVT-{start_id + i:04d}"
    return events

def append_to_processed(events):
    existing = []
    if os.path.exists(PROCESSED_PATH):
        with open(PROCESSED_PATH, "r") as f:
            existing = json.load(f)
    existing.extend(events)
    with open(PROCESSED_PATH, "w") as f:
        json.dump(existing, f, indent=2)

def run_full_batch(n_events=20):
    start_id = get_next_evt_id_start()
    generate_ai_events(n_events=n_events, out_path=CANDIDATES_PATH)
    with open(CANDIDATES_PATH, "r") as f:
        events = json.load(f)
    events = assign_event_ids(events, start_id)

    with open(REGISTER_PATH, "w") as f:
        json.dump(events, f, indent=2)

    print(f"📦 Generating logs for {len(events)} new events...")
    run_batch()

    append_to_processed(events)
    print(f"✅ Processed {len(events)} events and updated {PROCESSED_PATH}")
    os.remove(CANDIDATES_PATH)

if __name__ == "__main__":
    run_full_batch()
