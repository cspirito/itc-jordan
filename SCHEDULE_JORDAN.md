# Insider Threat Chronicles - Jordan Course Schedule

**Location:** Jordan
**Dates:** October 26-29, 2025
**Total Duration:** 12 hours across 4 sessions

---

## Course Overview

This intensive 4-session course covers the foundational concepts of insider threat detection and analysis. The course is structured around behavioral science, continuous monitoring, threat exploration, and human reliability programs. Advanced modules (5-7) are provided in the `Additional_Modules/` folder for self-study or future courses.

---

## Session Schedule

### **Session 1: Sunday, October 26, 2025**
**Time:** 11:00 AM - 2:00 PM (3 hours)
**Module:** 01 - Course Introduction

**Topics Covered:**
- Tool orientation (Jupyter, Python, Visual Studio Code)
- GitHub Copilot and AI-assisted coding introduction
- Course structure and learning objectives
- Setting up the development environment
- Introduction to insider threat concepts
- Hands-on: First Jupyter notebook exercises

**Learning Outcomes:**
- Students will be able to navigate Jupyter Lab
- Understand how to use AI assistants for code completion and learning
- Familiarity with course datasets and scenarios
- Successfully run Python code for basic log analysis

**Files:**
- `Day_1/01_Course_Introduction.ipynb`
- Supporting files in `Day_1/Module_1/`

---

### **Session 2: Monday, October 27, 2025 (Morning)**
**Time:** 9:00 AM - 11:45 AM (2.75 hours)
**Module:** 02 - Aberrant Behaviors and Continuous Monitoring

**Topics Covered:**
- Behavioral screening logic and thresholds
- False positive analysis and cost-aware monitoring
- Continuous evaluation vs. periodic screening
- Risk score calculations
- Statistical approaches to behavioral anomaly detection

**Learning Outcomes:**
- Understand the trade-offs in screening frequency
- Calculate and interpret behavioral risk scores
- Implement threshold-based detection logic
- Analyze false positive rates and mitigation strategies

**Files:**
- `Day_1/02_Aberrant_Behaviors_and_Continous_Monitoring.ipynb`

---

### **Session 3: Monday, October 27, 2025 (Afternoon)**
**Time:** 12:15 PM - 3:00 PM (2.75 hours)
**Module:** 03 - Insider Threat Exploration

**Topics Covered:**
- Multi-domain log analysis (logon, device, USB, HTTP)
- Session timeline reconstruction
- Anomaly detection using matplotlib and seaborn
- Pattern recognition in authentication logs
- Behavioral baseline establishment

**Learning Outcomes:**
- Load and parse multiple log formats (CSV, structured logs)
- Visualize user behavior over time
- Identify anomalous authentication patterns
- Build behavioral timelines using pandas

**Files:**
- `Day_2/03_Insider_Threat_Exploration.ipynb`
- Data files in `Day_2/Module_3/` (device.csv, http.csv, logon.csv, email.csv)

---

### **Session 4: Tuesday, October 28, 2025 (Morning)**
**Time:** 9:00 AM - 12:00 PM (3 hours)
**Module:** 04 - Applying Human Reliability Programs

**Topics Covered:**
- Psychometric indicator analysis
- Observable mapping to digital artifacts
- Clustering analysis for personnel grouping
- Risk factor correlation
- Report generation and visualization
- Integration of behavioral science with technical monitoring

**Learning Outcomes:**
- Map psychometric data to system observables
- Perform clustering analysis on personnel data
- Generate risk assessment reports
- Understand the connection between human factors and cyber indicators

**Files:**
- `Day_2/04_Applying_Human_Reliability_Programs.ipynb`
- Data files in `Day_2/Module_4/` (psychometric.csv)

---

## Daily Schedule Summary

| Day | Date | Time | Module | Topic |
|-----|------|------|--------|-------|
| **Sunday** | Oct 26 | 11:00 AM - 2:00 PM | Module 01 | Course Introduction |
| **Monday** | Oct 27 | 9:00 AM - 11:45 AM | Module 02 | Aberrant Behaviors & Monitoring |
| **Monday** | Oct 27 | 12:15 PM - 3:00 PM | Module 03 | Insider Threat Exploration |
| **Tuesday** | Oct 28 | 9:00 AM - 12:00 PM | Module 04 | Human Reliability Programs |

---

## Additional Modules (Optional/Advanced)

The following modules are available in the `Additional_Modules/` folder for students who wish to continue their learning beyond the core course:

### **Module 05: Sensor Placement and Observable Mapping**
**Estimated Time:** 3 hours

**Topics:**
- Mapping observables to DCS/IT systems
- Detection coverage analysis
- Sensor placement optimization
- Observable-to-system matrix construction

**Files:** `Additional_Modules/05_Sensor_Placement_Observable_Mapping.ipynb`

---

### **Module 06: Incident Response & Behavioral Reconstruction**
**Estimated Time:** 3 hours

**Topics:**
- Timeline building from multiple data sources
- Event labeling and classification
- Semi-supervised learning for threat detection
- Behavioral reconstruction techniques
- Insider threat simulators

**Files:**
- `Additional_Modules/06_Incident_Response_Handling_Behavioral_Reconstruction.ipynb`
- Simulators in `Additional_Modules/Module_6/insider_simulator/` and `Module_6/v2v_simulator/`

---

### **Module 07: Cyber Threat Intelligence and Model Refinement**
**Estimated Time:** 3 hours

**Topics:**
- Integrating external threat intelligence (TTPs)
- Feature engineering for ML models
- Drift detection in behavioral models
- Ensemble model construction
- Model refinement based on CTI feeds

**Files:** `Additional_Modules/07_Cyber Threat_Intelligence_and_Model_Refinement.ipynb`

---

## Break Schedule Recommendations

For optimal learning and retention, we recommend:

**3-Hour Sessions:**
- **10-minute break** at the 90-minute mark
- **5-minute micro-breaks** as needed

**Example for Session 1 (Sunday 1-4 PM):**
- 1:00 PM - 2:30 PM: Instruction and exercises
- 2:30 PM - 2:40 PM: Break
- 2:40 PM - 4:00 PM: Hands-on practice and Q&A

---

## Pre-Course Preparation

**Before Session 1 (Sunday, October 26), students should:**

1. ✅ Complete all steps in `STUDENT_SETUP.md`
2. ✅ Verify Python 3.9+ is installed
3. ✅ Create and activate virtual environment
4. ✅ Install all requirements via `pip install -r requirements.txt`
5. ✅ Configure Visual Studio Code with Python and Jupyter extensions
6. ✅ Set up GitHub Copilot (optional but recommended)
7. ✅ Set up Anthropic Claude integration (optional but recommended)
8. ✅ Successfully launch Jupyter Lab
9. ✅ Open and verify you can run cells in `Day_1/01_Course_Introduction.ipynb`

**Estimated setup time:** 1-2 hours

---

## Course Materials Checklist

Students should have access to:

- [ ] All notebooks in `Day_1/` and `Day_2/`
- [ ] Data files in module subdirectories
- [ ] `requirements.txt` with all dependencies installed
- [ ] `STUDENT_SETUP.md` for reference
- [ ] `README.md` for course overview
- [ ] `Documentation/` folder for slides and references
- [ ] `Profiles/` folder with insider threat actor profiles
- [ ] `HF_Taxonomy/` folder with behavioral taxonomy

---

## Instructor Notes

### Session Pacing

Each 3-hour session is structured as:
- **30 minutes:** Conceptual introduction and learning objectives
- **90 minutes:** Guided hands-on exercises with instructor support
- **10 minutes:** Break
- **50 minutes:** Advanced exercises and scenario application

### Teaching Approach

1. **Scenario-Driven:** All exercises reference the four insider threat scenarios
2. **Hands-On First:** Students write code before seeing solutions
3. **AI-Assisted Learning:** Encourage use of GitHub Copilot and Claude for exploration
4. **Progressive Complexity:** Each module builds on previous knowledge

### Support Resources

- **Profiles folder:** Contains detailed JSON profiles for each insider threat actor
- **Documentation folder:** Includes PowerPoint presentations and reference materials
- **CLAUDE.md:** Guidance for AI assistants working with the codebase
- **Student Learning Logs:** Module-specific documentation in each Day folder

---

## Technical Requirements Summary

### Hardware
- Laptop (macOS or Windows)
- Minimum 8GB RAM (16GB recommended)
- 5GB free disk space
- Stable internet connection

### Software
- Python 3.9 or higher
- Visual Studio Code
- Jupyter Lab (installed via requirements.txt)
- Git (for version control, optional)

### Accounts (Optional but Recommended)
- GitHub account (for Copilot)
- Anthropic API key (for Claude integration)

---

## Post-Course Learning Path

After completing Modules 1-4, students can:

1. **Self-Study Advanced Modules:** Work through Modules 5-7 in `Additional_Modules/`
2. **Scenario Deep Dives:** Explore the four insider threat scenarios in depth
3. **Simulator Practice:** Run the insider event simulators in Module_6
4. **Custom Analysis:** Apply techniques to your own organizational data
5. **Community Learning:** Share insights and questions with cohort

---

## Contact and Support

**During Course Hours:**
- Ask questions during live sessions
- Use AI assistants (Copilot/Claude) for immediate help
- Collaborate with fellow students

**After Course:**
- Review course materials and documentation
- Reference `STUDENT_SETUP.md` for troubleshooting
- Explore additional modules at your own pace

---

## Course Completion

By the end of Session 4 (Tuesday morning), students will have:

✅ Practical experience with Jupyter notebooks and Python data analysis
✅ Understanding of behavioral screening and continuous monitoring
✅ Ability to analyze multi-domain logs for insider threats
✅ Skills in psychometric analysis and observable mapping
✅ Foundation to continue with advanced modules independently
✅ Hands-on experience with real-world insider threat scenarios

---

**Welcome to the Insider Threat Chronicles - Jordan Course!**

We look forward to working with you over these four sessions to build your insider threat detection and analysis capabilities.
