# simulator/injector.py

from datetime import datetime
import pandas as pd

def inject_ble_backdoor_events(behavior_df):
    injected_events = [
        # USB copy
        {"timestamp": datetime(2025, 3, 1, 10, 10), "user": "jreyes", "action": "usb_insert"},
        {"timestamp": datetime(2025, 3, 1, 11, 5),  "user": "jreyes", "action": "file_access"},
        {"timestamp": datetime(2025, 3, 1, 11, 8),  "user": "jreyes", "action": "usb_eject"},

        # Offsite VPN session & firmware test
        {"timestamp": datetime(2025, 3, 2, 22, 3),  "user": "jreyes", "action": "logon"},
        {"timestamp": datetime(2025, 3, 2, 22, 8),  "user": "jreyes", "action": "firmware_test"},
        {"timestamp": datetime(2025, 3, 2, 22, 15), "user": "jreyes", "action": "vpn_connect"},

        # Suspicious outbound email
        {"timestamp": datetime(2025, 3, 2, 22, 45), "user": "jreyes", "action": "email_send"},

        # Firmware deployed
        {"timestamp": datetime(2025, 3, 3, 8, 10),  "user": "jreyes", "action": "file_access"},
        {"timestamp": datetime(2025, 3, 3, 8, 20),  "user": "jreyes", "action": "logoff"}
    ]

    injected_df = pd.DataFrame(injected_events)
    combined_df = pd.concat([behavior_df, injected_df]).sort_values("timestamp").reset_index(drop=True)
    return combined_df
