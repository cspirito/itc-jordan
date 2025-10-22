# main.py (updated)
from simulator.scheduler import generate_user_behaviors
from simulator.injector import inject_ble_backdoor_events
from simulator.writer import write_logs
from datetime import datetime, timedelta

if __name__ == "__main__":
    print("🧠 Starting simulation for March 1–7, 2025...")
    start_date = datetime(2025, 3, 1)
    end_date = datetime(2025, 3, 7)
    behavior_df = generate_user_behaviors(start_date, end_date)
    behavior_df = inject_ble_backdoor_events(behavior_df)

    print("📝 Writing structured logs...")
    write_logs(behavior_df)

    # Preview the timeline
    print(behavior_df.head(15))
    print(f"✅ Final timeline with injected insider actions: {len(behavior_df)} events.")
