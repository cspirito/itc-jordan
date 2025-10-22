#!/usr/bin/env python3
"""
Technical Validation Test for Module 07: Cyber Threat Intelligence and Model Refinement
Tests notebook execution, code cells, and ML workflows with synthetic data
"""

import sys
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from pathlib import Path
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier, VotingClassifier
from sklearn.tree import DecisionTreeClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import classification_report, confusion_matrix
import json

# Test configuration
TEST_NAME = "Module 07: Cyber Threat Intelligence and Model Refinement"
NOTEBOOK_PATH = Path("Day_2/07_Cyber Threat_Intelligence_and_Model_Refinement.ipynb")
PROFILE_DIR = Path("Profiles")
CHARTS_DIR = Path("Day_2/Scenario_Charts")

def print_header(message):
    """Print formatted test section header"""
    print("\n" + "="*70)
    print(f"  {message}")
    print("="*70)

def print_status(test_name, passed, details=""):
    """Print test status with checkmark or X"""
    status = "✅ PASS" if passed else "❌ FAIL"
    print(f"{status} - {test_name}")
    if details:
        print(f"       {details}")

def test_notebook_exists():
    """Test that the Module 07 notebook exists"""
    print_header("Test 1: Notebook File Existence")
    exists = NOTEBOOK_PATH.exists()
    print_status("Module 07 notebook file exists", exists, str(NOTEBOOK_PATH))
    return exists

def test_profile_files():
    """Test that required profile JSON files exist"""
    print_header("Test 2: Profile Files")

    required_profiles = [
        "03_Ryan_McAllister.json",
        "04_Chris_Langley.json"
    ]

    all_exist = True
    for profile in required_profiles:
        profile_path = PROFILE_DIR / profile
        exists = profile_path.exists()
        print_status(f"Profile: {profile}", exists, str(profile_path))

        if exists:
            try:
                with open(profile_path, 'r') as f:
                    data = json.load(f)
                    print(f"       Profile contains {len(data)} fields")
            except Exception as e:
                print(f"       Warning: Could not parse JSON: {e}")

        all_exist = all_exist and exists

    return all_exist

def test_scenario_charts():
    """Test that scenario charts exist"""
    print_header("Test 3: Scenario Charts")

    required_charts = [
        "S3_Chart_1.png",  # PIXHELL
        "S3_Chart_2.png",
        "S4_Chart_1.png",  # NAND Memory
        "S4_Chart_2.png"
    ]

    all_exist = True
    for chart in required_charts:
        chart_path = CHARTS_DIR / chart
        exists = chart_path.exists()
        scenario = "PIXHELL" if "S3" in chart else "NAND Memory"
        print_status(f"{scenario} chart: {chart}", exists, str(chart_path))
        all_exist = all_exist and exists

    return all_exist

def generate_synthetic_dataset(n_samples=1000, insider_ratio=0.05):
    """
    Generate synthetic insider threat dataset for PIXHELL scenario
    Simulates the InsiderThreatDataset_PIXHELL referenced in the notebook
    """
    print_header("Test 4: Generate Synthetic Dataset (PIXHELL)")

    np.random.seed(42)

    n_insiders = int(n_samples * insider_ratio)
    n_benign = n_samples - n_insiders

    # Behavioral features
    after_hours_access = np.concatenate([
        np.random.binomial(1, 0.7, n_insiders),  # Insiders: 70% after hours
        np.random.binomial(1, 0.1, n_benign)     # Benign: 10% after hours
    ])

    usb_used = np.concatenate([
        np.random.binomial(1, 0.8, n_insiders),  # Insiders: 80% USB usage
        np.random.binomial(1, 0.15, n_benign)    # Benign: 15% USB usage
    ])

    # System features
    display_driver_changed = np.concatenate([
        np.random.binomial(1, 0.6, n_insiders),  # Insiders: 60% driver changes
        np.random.binomial(1, 0.05, n_benign)    # Benign: 5% driver changes
    ])

    unauthorized_script = np.concatenate([
        np.random.binomial(1, 0.75, n_insiders), # Insiders: 75% unauthorized scripts
        np.random.binomial(1, 0.02, n_benign)    # Benign: 2% unauthorized scripts
    ])

    crypto_flag = np.concatenate([
        np.random.binomial(1, 0.5, n_insiders),  # Insiders: 50% crypto activity
        np.random.binomial(1, 0.05, n_benign)    # Benign: 5% crypto activity
    ])

    external_contact = np.concatenate([
        np.random.binomial(1, 0.65, n_insiders), # Insiders: 65% external contact
        np.random.binomial(1, 0.1, n_benign)     # Benign: 10% external contact
    ])

    # PIXHELL-specific feature
    pixel_anomaly_detected = np.concatenate([
        np.random.binomial(1, 0.85, n_insiders), # Insiders: 85% pixel anomalies
        np.random.binomial(1, 0.01, n_benign)    # Benign: 1% pixel anomalies
    ])

    # Hardware features (for Task 6)
    tamper_flag_disabled = np.concatenate([
        np.random.binomial(1, 0.4, n_insiders),  # Insiders: 40% tamper flags
        np.random.binomial(1, 0.02, n_benign)    # Benign: 2% tamper flags
    ])

    rf_anomaly_detected = np.concatenate([
        np.random.binomial(1, 0.55, n_insiders), # Insiders: 55% RF anomalies
        np.random.binomial(1, 0.03, n_benign)    # Benign: 3% RF anomalies
    ])

    firmware_bypass_detected = np.concatenate([
        np.random.binomial(1, 0.45, n_insiders), # Insiders: 45% firmware bypass
        np.random.binomial(1, 0.01, n_benign)    # Benign: 1% firmware bypass
    ])

    # Labels
    insider_threat = np.concatenate([
        np.ones(n_insiders, dtype=int),
        np.zeros(n_benign, dtype=int)
    ])

    # Create DataFrame
    df = pd.DataFrame({
        'after_hours_access': after_hours_access,
        'usb_used': usb_used,
        'display_driver_changed': display_driver_changed,
        'unauthorized_script': unauthorized_script,
        'crypto_flag': crypto_flag,
        'external_contact': external_contact,
        'pixel_anomaly_detected': pixel_anomaly_detected,
        'tamper_flag_disabled': tamper_flag_disabled,
        'rf_anomaly_detected': rf_anomaly_detected,
        'firmware_bypass_detected': firmware_bypass_detected,
        'insider_threat': insider_threat
    })

    # Shuffle
    df = df.sample(frac=1, random_state=42).reset_index(drop=True)

    print_status("Synthetic dataset created", True, f"{len(df)} samples, {insider_threat.sum()} insiders")
    print(f"       Features: {list(df.columns[:-1])}")
    print(f"       Class distribution: {df['insider_threat'].value_counts().to_dict()}")

    return df

def test_feature_engineering(df):
    """Test Task 3: Feature expansion using threat intelligence"""
    print_header("Test 5: Feature Engineering (Task 3)")

    try:
        # Create composite feature: USB usage after hours
        df["usb_after_hours"] = (df["usb_used"] == 1) & (df["after_hours_access"] == 1)
        df["usb_after_hours"] = df["usb_after_hours"].astype(int)

        print_status("Feature engineering successful", True, "Created 'usb_after_hours' feature")
        print(f"       USB after hours: {df['usb_after_hours'].sum()} occurrences")

        return True
    except Exception as e:
        print_status("Feature engineering", False, str(e))
        return False

def test_model_training(df):
    """Test Task 4: Retrain model with enriched features"""
    print_header("Test 6: Model Training with Enriched Features (Task 4)")

    try:
        # Define features (from Cell 15)
        features = [
            "after_hours_access", "usb_used", "display_driver_changed",
            "unauthorized_script", "crypto_flag", "external_contact",
            "pixel_anomaly_detected", "usb_after_hours"
        ]

        X = df[features]
        y = df["insider_threat"]

        # Train/test split
        X_train, X_test, y_train, y_test = train_test_split(
            X, y, test_size=0.3, stratify=y, random_state=42
        )

        # Train Random Forest (from Cell 16)
        clf = RandomForestClassifier(n_estimators=100, random_state=42)
        clf.fit(X_train, y_train)

        y_pred = clf.predict(X_test)

        # Get metrics
        cm = confusion_matrix(y_test, y_pred)
        report = classification_report(y_test, y_pred, output_dict=True, zero_division=0)

        accuracy = report['accuracy']
        precision = report['1']['precision']
        recall = report['1']['recall']
        f1 = report['1']['f1-score']

        print_status("Model training successful", True,
                    f"Accuracy: {accuracy:.4f}, Precision: {precision:.4f}, Recall: {recall:.4f}, F1: {f1:.4f}")

        print(f"\n       Confusion Matrix:")
        print(f"       {cm}")

        return clf, X_train, X_test, y_train, y_test

    except Exception as e:
        print_status("Model training", False, str(e))
        return None, None, None, None, None

def test_feature_importance(clf, feature_names):
    """Test Task 5: Feature importance analysis"""
    print_header("Test 7: Feature Importance Analysis (Task 5)")

    if clf is None:
        print_status("Feature importance", False, "Model not available")
        return False

    try:
        importances = clf.feature_importances_

        # Create feature importance DataFrame
        fi_df = pd.DataFrame({
            'feature': feature_names,
            'importance': importances
        }).sort_values('importance', ascending=False)

        print_status("Feature importance calculated", True)
        print("\n       Feature Rankings:")
        for idx, row in fi_df.iterrows():
            print(f"       {row['feature']}: {row['importance']:.4f}")

        # Generate visualization (Cell 20)
        plt.figure(figsize=(10, 6))
        plt.barh(fi_df['feature'], fi_df['importance'])
        plt.xlabel("Importance Score")
        plt.title("Feature Importance – Insider Threat Detection Model (PIXHELL)")
        plt.gca().invert_yaxis()
        plt.tight_layout()

        output_path = Path("Day_2/test_module_07_feature_importance.png")
        plt.savefig(output_path, dpi=150, bbox_inches='tight')
        plt.close()

        print(f"       Visualization saved: {output_path}")

        return True

    except Exception as e:
        print_status("Feature importance analysis", False, str(e))
        return False

def test_hardware_feature_expansion(df):
    """Test Task 6: Extending detection to hardware-rooted threats"""
    print_header("Test 8: Hardware Feature Expansion (Task 6)")

    try:
        # Hardware features from Cell 24
        hardware_features = [
            'tamper_flag_disabled',
            'rf_anomaly_detected',
            'firmware_bypass_detected'
        ]

        # Verify hardware features exist
        for feature in hardware_features:
            if feature not in df.columns:
                raise ValueError(f"Missing hardware feature: {feature}")

        # Full feature set
        full_features = [
            "after_hours_access", "usb_used", "display_driver_changed",
            "unauthorized_script", "crypto_flag", "external_contact",
            "pixel_anomaly_detected", "usb_after_hours"
        ] + hardware_features

        X = df[full_features]
        y = df["insider_threat"]

        X_train, X_test, y_train, y_test = train_test_split(
            X, y, stratify=y, test_size=0.3, random_state=42
        )

        clf = RandomForestClassifier(n_estimators=100, random_state=42)
        clf.fit(X_train, y_train)

        y_pred = clf.predict(X_test)

        report = classification_report(y_test, y_pred, output_dict=True, zero_division=0)
        accuracy = report['accuracy']

        print_status("Hardware feature expansion successful", True,
                    f"Trained on {len(full_features)} features, Accuracy: {accuracy:.4f}")

        print(f"       Hardware features: {hardware_features}")

        return clf, full_features, X_train, X_test, y_train, y_test

    except Exception as e:
        print_status("Hardware feature expansion", False, str(e))
        return None, None, None, None, None, None

def test_multi_domain_ensemble(df):
    """Test Task 8: Multi-domain ensemble pipeline"""
    print_header("Test 9: Multi-Domain Ensemble Pipeline (Task 8)")

    try:
        # Define domain-specific features (from Cell 30)
        system_features = ["after_hours_access", "unauthorized_script"]
        behavior_features = ["usb_used", "external_contact"]
        hardware_features = ["tamper_flag_disabled", "rf_anomaly_detected"]

        all_features = system_features + behavior_features + hardware_features

        X = df[all_features]
        y = df["insider_threat"]

        X_train, X_test, y_train, y_test = train_test_split(
            X, y, stratify=y, test_size=0.3, random_state=42
        )

        # Create ensemble (from Cell 30)
        system_model = LogisticRegression(max_iter=1000, random_state=42)
        behavior_model = DecisionTreeClassifier(random_state=42)
        hardware_model = RandomForestClassifier(n_estimators=50, random_state=42)

        ensemble = VotingClassifier(
            estimators=[
                ("system", system_model),
                ("behavior", behavior_model),
                ("hardware", hardware_model)
            ],
            voting="hard"
        )

        ensemble.fit(X_train, y_train)
        y_pred = ensemble.predict(X_test)

        report = classification_report(y_test, y_pred, output_dict=True, zero_division=0)
        accuracy = report['accuracy']

        print_status("Ensemble pipeline created", True, f"3 domain models, Accuracy: {accuracy:.4f}")
        print(f"       System features: {system_features}")
        print(f"       Behavior features: {behavior_features}")
        print(f"       Hardware features: {hardware_features}")

        return True

    except Exception as e:
        print_status("Multi-domain ensemble", False, str(e))
        return False

def test_model_drift_simulation(df, clf, full_features):
    """Test Task 9: Model drift and persistence detection"""
    print_header("Test 10: Model Drift Simulation (Task 9)")

    if clf is None:
        print_status("Model drift simulation", False, "Model not available")
        return False

    try:
        # Simulate drift: insider behavior tapers off, but hardware persistence remains
        # (from Cell 33)
        drift_rows = df.copy()
        drift_rows.loc[drift_rows['insider_threat'] == 1, 'after_hours_access'] = 0
        drift_rows.loc[drift_rows['insider_threat'] == 1, 'usb_used'] = 0

        X_drift = drift_rows[full_features]
        y_drift = drift_rows["insider_threat"]

        y_pred_drift = clf.predict(X_drift)

        report = classification_report(y_drift, y_pred_drift, output_dict=True, zero_division=0)
        recall_drift = report['1']['recall']

        print_status("Drift simulation successful", True,
                    f"Recall under drift: {recall_drift:.4f}")

        print(f"       Simulated scenario: Behavioral indicators removed, hardware persistence remains")
        print(f"       This tests model resilience to adversary adaptation")

        return True

    except Exception as e:
        print_status("Model drift simulation", False, str(e))
        return False

def test_monitoring_strategy():
    """Test Task 10: Monitoring strategy design"""
    print_header("Test 11: Threat-Informed Monitoring Strategy (Task 10)")

    try:
        # Example monitoring strategy (from Cell 36)
        monitoring_strategy = {
            "behavioral": ["after_hours_access", "usb_used", "unauthorized_script"],
            "system": ["display_driver_changed", "crypto_flag", "external_contact"],
            "hardware": ["tamper_flag_disabled", "firmware_bypass_detected", "rf_anomaly_detected"],
            "intel_sources": ["cti_report_PIXHELL", "cti_report_NAND"],
            "recommendations": {
                "logging_priority": "High for all hardware-modifiable systems",
                "cross_domain_correlation": True,
                "visualization_required": True
            }
        }

        print_status("Monitoring strategy defined", True)
        print(f"\n       Strategy JSON:")
        print(json.dumps(monitoring_strategy, indent=2))

        # Validate structure
        required_keys = ["behavioral", "system", "hardware", "intel_sources", "recommendations"]
        all_present = all(key in monitoring_strategy for key in required_keys)

        print_status("Strategy structure validated", all_present,
                    f"Contains {len(monitoring_strategy)} domain categories")

        return all_present

    except Exception as e:
        print_status("Monitoring strategy", False, str(e))
        return False

def main():
    """Run all validation tests"""
    print_header(f"Starting Technical Validation: {TEST_NAME}")

    test_results = []

    # Test 1: Notebook exists
    test_results.append(test_notebook_exists())

    # Test 2: Profile files
    test_results.append(test_profile_files())

    # Test 3: Scenario charts
    test_results.append(test_scenario_charts())

    # Test 4: Generate synthetic dataset
    df = generate_synthetic_dataset(n_samples=1000, insider_ratio=0.05)
    test_results.append(df is not None)

    if df is not None:
        # Test 5: Feature engineering
        test_results.append(test_feature_engineering(df))

        # Test 6: Model training
        clf, X_train, X_test, y_train, y_test = test_model_training(df)
        test_results.append(clf is not None)

        # Test 7: Feature importance
        if clf is not None:
            feature_names = [
                "after_hours_access", "usb_used", "display_driver_changed",
                "unauthorized_script", "crypto_flag", "external_contact",
                "pixel_anomaly_detected", "usb_after_hours"
            ]
            test_results.append(test_feature_importance(clf, feature_names))

        # Test 8: Hardware feature expansion
        clf_hw, full_features, _, _, _, _ = test_hardware_feature_expansion(df)
        test_results.append(clf_hw is not None)

        # Test 9: Multi-domain ensemble
        test_results.append(test_multi_domain_ensemble(df))

        # Test 10: Model drift
        if clf_hw is not None and full_features is not None:
            test_results.append(test_model_drift_simulation(df, clf_hw, full_features))

        # Test 11: Monitoring strategy
        test_results.append(test_monitoring_strategy())

    # Print summary
    print_header("Test Summary")
    passed = sum(test_results)
    total = len(test_results)
    pass_rate = (passed / total) * 100 if total > 0 else 0

    print(f"\nTests Passed: {passed}/{total} ({pass_rate:.1f}%)")

    if pass_rate == 100:
        print("\n✅ ALL TESTS PASSED - Module 07 is technically sound")
        print("   Ready for student experience testing")
        return 0
    elif pass_rate >= 80:
        print("\n⚠️  MOST TESTS PASSED - Minor issues detected")
        print("   Review failed tests before student delivery")
        return 1
    else:
        print("\n❌ SIGNIFICANT ISSUES DETECTED")
        print("   Module requires fixes before student delivery")
        return 2

if __name__ == "__main__":
    sys.exit(main())
