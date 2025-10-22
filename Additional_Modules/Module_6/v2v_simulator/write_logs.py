import os
import pandas as pd

LOG_DIR = "data/scenario2"

def write_log_entries(log_type, entries):
    file_path = os.path.join(LOG_DIR, f"{log_type}_logs.csv")
    df_new = pd.DataFrame(entries)
    if os.path.exists(file_path):
        df_existing = pd.read_csv(file_path)
        df_combined = pd.concat([df_existing, df_new], ignore_index=True)
    else:
        df_combined = df_new
    # df_combined['timestamp'] = pd.to_datetime(df_combined['timestamp'], format='ISO8601')
    df_combined['timestamp'] = pd.to_datetime(df_combined['timestamp'], format='mixed', errors='coerce')
    df_combined.sort_values(by='timestamp', inplace=True)
    df_combined.to_csv(file_path, index=False)
