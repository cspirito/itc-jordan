# simulator/writer.py

import os
import pandas as pd

OUTPUT_DIR = "data/output"

def write_logs(behavior_df):
    os.makedirs(OUTPUT_DIR, exist_ok=True)

    def write_filtered(df, action_type, columns, filename):
        filtered = df[df["action"] == action_type].copy()
        filtered[columns].to_csv(os.path.join(OUTPUT_DIR, filename), index=False)

    # 1. Logon / Logoff
    write_filtered(behavior_df, "logon", ["timestamp", "user"], "logon_activity.csv")
    write_filtered(behavior_df, "logoff", ["timestamp", "user"], "logoff_activity.csv")

    # 2. USB Actions
    write_filtered(behavior_df, "usb_insert", ["timestamp", "user"], "usb_insert_logs.csv")
    write_filtered(behavior_df, "usb_eject", ["timestamp", "user"], "usb_eject_logs.csv")

    # 3. File Access
    write_filtered(behavior_df, "file_access", ["timestamp", "user"], "file_access_logs.csv")

    # 4. VPN
    write_filtered(behavior_df, "vpn_connect", ["timestamp", "user"], "vpn_logs.csv")

    # 5. Firmware
    write_filtered(behavior_df, "firmware_test", ["timestamp", "user"], "firmware_test_logs.csv")

    # 6. Email
    email_df = behavior_df[behavior_df["action"].isin(["email_send", "email_receive"])].copy()
    email_df["direction"] = email_df["action"].apply(lambda x: "outbound" if x == "email_send" else "inbound")
    email_df["subject"] = email_df.apply(lambda row: 
        "Firmware Log Attached" if row["user"] == "jreyes" and row["direction"] == "outbound" else "RE: Project Sync", axis=1)
    email_df["recipient"] = email_df.apply(lambda row: 
        "external@bt-support.net" if row["user"] == "jreyes" and row["direction"] == "outbound" else "team@company.local", axis=1)
    email_df["is_suspicious"] = email_df["recipient"].apply(lambda r: r.endswith("bt-support.net"))

    email_df[["timestamp", "user", "direction", "recipient", "subject", "is_suspicious"]].to_csv(
        os.path.join(OUTPUT_DIR, "email_logs.csv"), index=False
    )

    print(f"✅ Log files written to: {OUTPUT_DIR}")
