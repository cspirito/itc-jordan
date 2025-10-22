import time
from wrapper_batch_simulator import run_full_batch

TOTAL_EVENTS = 1000
BATCH_SIZE = 20
NUM_BATCHES = TOTAL_EVENTS // BATCH_SIZE

for i in range(NUM_BATCHES):
    print(f"\n🚀 Starting batch {i+1} of {NUM_BATCHES}...")
    run_full_batch(n_events=BATCH_SIZE)
    time.sleep(1)  # optional: delay to avoid hitting rate limits or to visually monitor
