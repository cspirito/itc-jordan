import pandas as pd
import numpy as np

def generate_insider_threat_dataset(num_rows=1000, threat_ratio=0.15, seed=42):
    np.random.seed(seed)

    features = [
        "unusual_hours",
        "badge_tailgate",
        "file_exfil",
        "usb_inserted",
        "large_print_jobs",
        "multiple_logon_failures",
        "sensitive_file_access",
        "unapproved_software_use"
    ]

    # Generate labels
    labels = np.random.choice(
        [0, 1], size=num_rows, p=[1 - threat_ratio, threat_ratio]
    )

    data = []
    for i in range(num_rows):
        row = {}
        label = labels[i]

        for feature in features:
            # For insider threats, raise the likelihood of some behaviors
            if label == 1:
                row[feature] = np.random.binomial(1, 0.6 if feature in ["file_exfil", "unusual_hours", "usb_inserted"] else 0.4)
            else:
                row[feature] = np.random.binomial(1, 0.1 if feature in ["file_exfil", "unusual_hours", "usb_inserted"] else 0.2)

        row["insider_threat"] = label
        data.append(row)

    return pd.DataFrame(data)

# Generate training data
df_train = generate_insider_threat_dataset(num_rows=5000, seed=1)
df_train.to_csv("training_data.csv", index=False)

# Generate validation data (optional, for tuning)
df_val = generate_insider_threat_dataset(num_rows=500, seed=2)
df_val.to_csv("validation_data.csv", index=False)

# Generate test data
df_test = generate_insider_threat_dataset(num_rows=2000, seed=3)
df_test.to_csv("test_data.csv", index=False)

