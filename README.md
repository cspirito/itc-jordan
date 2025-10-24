# Insider Threat Analysis Course - Jordan

**Course Dates:** October 26-29, 2025 | **Location:** Jordan | **Duration:** 12 hours (4 sessions)

Welcome to the Insider Threat Analysis Course repository. This is a hands-on, scenario-driven training program designed to build your technical and analytical skills for detecting, profiling, and responding to insider threats in operational and critical infrastructure environments.

> **📅 See [SCHEDULE_JORDAN.md](SCHEDULE_JORDAN.md) for detailed session schedule and times**
>
> **🔧 See [STUDENT_SETUP.md](STUDENT_SETUP.md) for environment setup instructions (Mac & Windows)**

---

## 🧠 Course Description

This course blends behavioral science, system observability, cyber threat intelligence, and machine learning to help analysts understand and detect insider threats. Students engage with real-world-inspired scenarios featuring malicious insiders, each mapped across the five stages of insider threat escalation. Through progressively complex tasks, you'll reconstruct behavioral timelines, engineer detection models, and refine them using threat-informed features.

---

## 🎯 What You'll Learn

- How to map psychometric indicators to digital observables
- How to build timelines from multi-domain logs (logon, device, USB, etc.)
- How to conduct detection gap analysis and behavioral annotation
- Understanding of behavioral screening and continuous monitoring approaches
- Practical skills in Python data analysis and visualization for threat detection

---

## 🗂 Course Modules

### 📅 Day 1 – Foundation & Behavioral Monitoring (Sunday & Monday Morning)

**Session 1: Sunday, Oct 26, 11 AM - 2 PM**
1. **Module 01** – *Course Introduction*
   Tool orientation (Jupyter, Python, GitHub Copilot), course structure, AI-assisted coding

**Session 2: Monday, Oct 27, 9-11:45 AM**
2. **Module 02** – *Aberrant Behaviors and Continuous Monitoring*
   Screening logic, false positives, cost-aware thresholding, risk score calculations

---

### 📅 Day 2 – Threat Analysis & Human Factors (Monday Afternoon & Tuesday Morning)

**Session 3: Monday, Oct 27, 12:15-3:00 PM**
3. **Module 03** – *Insider Threat Exploration*
   Logon session analysis, multi-domain logs, anomaly detection using matplotlib

**Session 4: Tuesday, Oct 28, 9-12 AM**
4. **Module 04** – *Applying Human Reliability Programs*
   Psychometric clustering, observable mapping, report generation

---

### 📚 Additional Modules (Optional/Advanced)

Advanced modules are available in the `Additional_Modules/` folder for self-study or future courses:

5. **Module 05** – *Sensor Placement and Observable Mapping*
   Mapping observables to DCS/IT systems, visualizing detection coverage
6. **Module 06** – *Incident Response & Behavioral Reconstruction*
   Timeline building, event labeling, semi-supervised learning
7. **Module 07** – *Cyber Threat Intelligence and Model Refinement*
   Integrating TTPs, feature engineering, drift detection, ensemble models

---

## 🧪 Insider Threat Scenarios

Each scenario is paired with a complete insider profile, logs, and threat intelligence briefings:

- **Scenario 1**: *Bluetooth Backdoor* – BLE firmware misuse at border checkpoints *(Dr. Julian Reyes)*  
- **Scenario 2**: *Worms on Wheels* – V2V fleet manipulation in nuclear transport *(Marcus Bennett)*  
- **Scenario 3**: *PIXHELL* – Air-gapped exfiltration via display steganography *(Ryan McAllister)*  
- **Scenario 4**: *NAND Pinout Manipulation* – Persistent hardware implant via firmware override *(Chris Langley)*

📂 `Scenario_Charts/` contains supporting visualizations for each attack.

---

## 🧬 Repository Structure

```plaintext
Day_1/                           # Sessions 1-2 (Sunday afternoon, Monday morning)
├── 01_Course_Introduction.ipynb
├── 02_Aberrant_Behaviors_and_Continous_Monitoring.ipynb
├── Module_1/                    # Course introduction materials
├── ABP_Charts/                  # Behavioral indicator visualizations
├── logs/                        # Audit log examples (e.g., Modbus)

Day_2/                           # Sessions 3-4 (Monday afternoon, Tuesday morning)
├── 03_Insider_Threat_Exploration.ipynb
├── 04_Applying_Human_Reliability_Programs.ipynb
├── Module_3/                    # Multi-domain log datasets (device, http, logon, email)
├── Module_4/                    # Psychometric data and analysis files
├── Scenario_Charts/             # Scenario illustrations (S1–S4)

Additional_Modules/              # Optional advanced content for self-study
├── 05_Sensor_Placement_Observable_Mapping.ipynb
├── 06_Incident_Response_Handling_Behavioral_Reconstruction.ipynb
├── 07_Cyber Threat_Intelligence_and_Model_Refinement.ipynb
├── Module_5/, Module_6/         # Advanced data, simulators, and scripts

Documentation/                   # Supporting docs, PPTs, and references
HF_Taxonomy/                     # Human factor taxonomy and versions
Profiles/                        # Insider JSON profiles used in simulations
SCHEDULE_JORDAN.md               # Detailed course schedule with session times
STUDENT_SETUP.md                 # Setup instructions for Mac and Windows
