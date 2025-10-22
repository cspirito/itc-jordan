# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Repository Overview

This is a hands-on insider threat analysis training course designed for security analysts working in critical infrastructure and nuclear security environments. The course teaches behavioral science, system observability, cyber threat intelligence, and machine learning for detecting insider threats.

The repository is organized as a 2-day workshop with Jupyter notebooks as the primary teaching medium, supplemented by Python simulators, realistic log data, insider profiles, and threat scenarios.

## Environment Setup

This repository uses a Python 3.9 virtual environment (see `pyvenv.cfg`).

**Initial setup:**
```bash
# Activate the virtual environment
source bin/activate

# Install dependencies (if needed)
pip install -r requirements.txt

# Launch Jupyter Lab
jupyter lab
```

**Common commands:**
```bash
# Start Jupyter Lab for interactive notebooks
jupyter lab

# Run a specific Python script (e.g., log generator)
python Day_2/Module_6/insider_simulator/main.py

# Generate insider threat dataset
python Day_2/Module_5/generate_insider_threat_dataset.py

# Deactivate virtual environment when done
deactivate
```

## Course Structure

The course follows a progressive 2-day structure:

### Day 1: Behavioral Foundations & Detection
- **Module 01**: Course Introduction (Jupyter, Python, GitHub Copilot orientation)
- **Module 02**: Aberrant Behaviors and Continuous Monitoring (screening logic, false positives)
- **Module 03**: Insider Threat Exploration (logon analysis, anomaly detection with matplotlib)
- **Module 04**: Applying Human Reliability Programs (psychometric clustering, observable mapping)

### Day 2: System Integration & Threat Modeling
- **Module 05**: Sensor Placement and Observable Mapping (DCS/IT systems, detection coverage)
- **Module 06**: Incident Response & Behavioral Reconstruction (timeline building, event labeling)
- **Module 07**: Cyber Threat Intelligence and Model Refinement (TTPs, feature engineering, drift detection)

## Key Directories

- **`Day_1/`**, **`Day_2/`**: Course modules as Jupyter notebooks (.ipynb)
- **`Day_1/Module_3/`**, **`Day_1/Module_4/`**: Large CSV datasets (device.csv, http.csv, logon.csv, email.csv, psychometric.csv)
- **`Day_1/logs/`**: Generated Modbus audit logs for exercises
- **`Day_1/ABP_Charts/`**: Behavioral indicator visualizations
- **`Day_2/Module_5/`**: ML training/test datasets and data generator
- **`Day_2/Module_6/insider_simulator/`**: Behavioral event simulator (generates user behaviors with injected insider actions)
- **`Day_2/Module_6/v2v_simulator/`**: Vehicle-to-vehicle attack simulator for Scenario 2
- **`Day_2/Scenario_Charts/`**: Attack scenario visualizations (S1–S4)
- **`Profiles/`**: JSON profiles of insider threat actors (Dr. Julian Reyes, Marcus Bennett, Ryan McAllister, Chris Langley)
- **`HF_Taxonomy/`**: Human factors taxonomy with observables (observables.json, stages.json)
- **`Documentation/`**: Course slides, installation docs, scenario presentations

## Insider Threat Scenarios

Four realistic scenarios map to the 5-stage insider threat escalation model:

1. **Bluetooth Backdoor** (Dr. Julian Reyes): BLE firmware backdoor in radiation sensors
2. **Worms on Wheels** (Marcus Bennett): V2V fleet manipulation in nuclear transport
3. **PIXHELL** (Ryan McAllister): Air-gapped exfiltration via display steganography
4. **NAND Pinout Manipulation** (Chris Langley): Persistent hardware implant via firmware override

Each profile includes:
- Detailed behavioral indicators mapped to 5 threat stages
- Digital observables and TTPs
- Work history, psychometrics, and motivations

## Working with Jupyter Notebooks

All course content is delivered through Jupyter notebooks. When modifying notebooks:

**Read notebooks:**
```bash
# Use the Read tool to examine notebook content
# Notebooks are in .ipynb format with cells containing markdown or code
```

**Edit notebook cells:**
```bash
# Use NotebookEdit tool to modify specific cells
# Cells are identified by cell_id (e.g., "cell-5")
```

**Common notebook patterns:**
- Markdown cells for instruction and context
- Code cells with Python for data analysis (pandas, matplotlib, numpy, scikit-learn)
- Interactive exercises where students fill in code
- Data enrichment workflows (loading CSVs, merging dataframes, visualization)

## Data Analysis Patterns

The notebooks emphasize hands-on threat detection using real-world-inspired datasets:

**Typical workflow:**
1. Load log data (CSV or custom format) into pandas DataFrames
2. Parse/clean data with regex or structured parsing
3. Enrich with reference data (e.g., Modbus function code lookups)
4. Visualize with matplotlib/seaborn (timelines, scatter plots, anomaly detection)
5. Apply ML models (scikit-learn for clustering, classification, anomaly detection)

**Example data sources:**
- `logon.csv`: Authentication events
- `device.csv`: USB device connections
- `http.csv`: Web traffic logs
- `email.csv`: Email activity
- `psychometric.csv`: Personnel assessment data
- `modbus_audit.log`: Industrial control system (Modbus protocol) logs

## Simulators and Generators

### Insider Event Simulator (Module 6)
Located in `Day_2/Module_6/insider_simulator/`:
- `main.py`: Entry point for behavioral timeline simulation
- `simulator/scheduler.py`: Generates baseline user behaviors
- `simulator/injector.py`: Injects malicious insider activities (e.g., BLE backdoor events)
- `simulator/writer.py`: Outputs structured logs

**Usage:**
```bash
cd Day_2/Module_6/insider_simulator
python main.py
```

### V2V Attack Simulator
Located in `Day_2/Module_6/v2v_simulator/`:
- Simulates vehicle-to-vehicle communication attacks (Scenario 2)
- Generates event logs showing fleet manipulation

### Data Generator (Module 5)
```bash
python Day_2/Module_5/generate_insider_threat_dataset.py
```
Generates training/test datasets for machine learning exercises.

## Human Factors Taxonomy

`HF_Taxonomy/` contains the behavioral framework used throughout the course:

- **`observables.json`**: Digitally detectable behavioral indicators (e.g., unusual logon times, USB usage spikes)
- **`stages.json`**: 5-stage insider threat progression model
- **`consolidate_observables.py`**: Utility to merge and deduplicate observables

**Observable structure:**
```json
{
  "id": "OBS-001",
  "text": "Repeated failed authentication attempts",
  "sources": ["logon", "audit"],
  "digitally_detectable": true,
  "tags": ["stage-2", "technical"],
  "related_to": ["OBS-002"]
}
```

## Log Format Examples

### Modbus Audit Logs
Generated by notebooks in Day 1, Module 1:
```
2025-05-01T00:30:00Z level=INFO src_ip=192.168.1.10 src_port=502 dst_ip=192.168.1.20 function=0x03 function_name="Read Holding Registers" start_address=40001 quantity=6 response="Success" data="[32,45,10,0,255,12]"
```

Fields include: timestamp, level, src_ip, dst_ip, function code, register addresses, response status.

## Git Workflow

**Current branch:** main
**Main branch for PRs:** main

**Modified files (as of session start):**
- Day_1 notebooks (01–04)
- Day_2 notebooks (02, 03, 05)
- Day_1/logs/modbus_audit.log

When committing, ensure generated log files and large datasets are excluded per `.gitignore`.

## Key Technologies

- **Python 3.9** with virtual environment
- **Jupyter Lab/Notebook** for interactive teaching
- **Data Science:** pandas, numpy, matplotlib, seaborn
- **ML/AI:** scikit-learn for clustering, classification, anomaly detection
- **NLP:** nltk, textblob for text analysis
- **Visualization:** matplotlib, seaborn for behavioral timelines and anomaly detection

## Course Philosophy

This course emphasizes:
- **Scenario-driven learning**: All exercises tied to realistic insider threat actors
- **Progressive complexity**: From basic behavioral indicators (Day 1) to ML-driven detection (Day 2)
- **Hands-on analysis**: Students write code, analyze logs, build models
- **Defensive security only**: Detection, behavioral reconstruction, threat modeling (not offensive capabilities)

## Notes for AI Assistants

- This is **educational content for defensive security training**
- Do not enhance or create offensive capabilities
- The insider profiles and scenarios are fictional, designed for training purposes
- Log data is synthetic or anonymized for educational use
- When modifying notebooks, preserve the pedagogical structure (instruction → exercise → solution)
- Students use GitHub Copilot in VS Code as part of the learning experience
