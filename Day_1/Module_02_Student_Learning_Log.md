# Module 02: Student Learning Log
## Aberrant Behaviors and Continuous Monitoring

**Student Profile:** Alex Thompson, Security Analyst
**Background:** 3 years in IT security, completed Module 01 (Jupyter/Python fundamentals)
**Date:** 2025-10-19
**Start Time:** 10:45 AM (5-minute break after Module 01)

---

## Pre-Module Expectations

**What I hope to learn:**
- How aberrant behaviors relate to insider threats
- Statistical methods for threat detection
- Practical techniques for vetting and monitoring

**Questions from Module 01:**
- Module 01's completion message mentioned "insider threat detection" and "anomaly detection" - is THIS where we learn that?
- How do the Python skills apply to real security scenarios?

---

## Session Log

### 10:45 AM - Module Introduction (Cell 0)

**Content:** Module overview with topics and exercises

**Topics Covered:**
1. Aberrant Behavior Prediction: Initial and Periodic Vetting
2. Initial/Periodic Vetting Components (Screening Tool)
3. Accurately Predicting The Insider Threat
4. Example 1: Intoxicated Workers
5. Example 2: Insider Adversaries Amongst Vetted Workers

**Exercises Listed:**
- Exercise 1: Bayes' Rule
- Exercise 2: Confusion Matrix
- Exercise 3: Vetting Tool at Scale
- Exercise 4: Threshold Tuning
- Exercise 5: Cost Optimization
- Synthetic Screening Population

**First Impression:** This looks substantial - 5 examples, 6 exercises. The tip says "document your assumptions, thresholds, and lessons learned." I'll take detailed notes.

**Time spent:** 3 minutes

**Cumulative time:** 0:03

---

### 10:48 AM - Aberrant Behaviors Concept (Cell 1)

**Content:** Defining vetting vs. continuous monitoring

**Key Concepts:**

**Initial and Periodic Vetting:**
- Conducted during hiring or at intervals
- Identifies pre-existing vulnerabilities
- Baseline for behavioral norms

**Continuous Monitoring:**
- Detects changes over time
- Tracks progression: vulnerabilities → security violations
- Early intervention opportunity

**Notes:** This distinction makes sense. Vetting is a snapshot, monitoring is a movie. You need both.

**Connection to my work:** We do background checks (vetting) but our EDR and SIEM are continuous monitoring.

**Time spent:** 3 minutes

**Cumulative time:** 0:06

---

### 10:51 AM - Behavioral Risk Trajectory Chart (Cell 2)

**Content:** Visual framework for threat progression

**Chart Analysis (ABP_Chart_1.png):**
- **X-axis:** Time
- **Y-axis:** Risk level
- **Green zone:** Initial/Periodic Vetting
- **Yellow-to-red gradient:** Continuous Monitoring
- **Progression:** Vulnerabilities → Aberrant Behavior → Malicious Action → Security Violation

**Signal vs. Noise:**
- Red line (Signal): Harmful behavior becoming apparent
- Green line (Noise): Normal background behavior
- Detection accuracy depends on gap between signal and noise

**Intervention Framework:**
- Detect → Deter → Defeat → Respond
- Through: Investigation, Adjudication, Mitigation, Intervention

**Aha Moment #1:** "Signal-to-noise ratio is the key challenge! This is exactly what we face in SIEM alert tuning - too much noise drowns out real threats."

**Time spent:** 6 minutes

**Cumulative time:** 0:12

---

### 10:57 AM - Vetting Components (Cell 3)

**Content:** Screening domains for trustworthiness assessment

**Chart Analysis (ABP_Chart_2.png):**

**Screening Categories:**
1. Professional/Educational: Employment, Education verification
2. Behavioral/Health: Criminal background, Drug/Alcohol, Medical, Psychological
3. Identity/Financial: Identity verification, Credit check
4. Security: Clearance, Military records
5. Civic/Social: Citizenship, Social media, Personal references

**Output:** Trustworthiness & Reliability Assessment

**Notes:**
- This is comprehensive - nuclear industry takes vetting seriously
- Social media checks are standard now (we do this too)
- All feeds into single T&R score

**Thought:** Even with all these checks, the module seems to be setting up that vetting alone isn't enough. Let's see...

**Time spent:** 4 minutes

**Cumulative time:** 0:16

---

### 11:01 AM - Confusion Matrix Introduction (Cell 4)

**Content:** Framework for evaluating screening effectiveness

**Chart Analysis (ABP_Chart_3.png and ABP_Chart_4.png):**

**Confusion Matrix:**
```
                    Reality: Threat (+)    Reality: No Threat (-)
Tool Flags (+)      True Positive ✅        False Positive ⚠️
Tool Doesn't Flag (-) False Negative ❌     True Negative ✅
```

**Key Insights:**
- **True Positives:** Ideal outcome (correctly catch threats)
- **False Negatives:** Most dangerous (miss real threats)
- **False Positives:** Disruptive but preferable to FN
- **True Negatives:** Efficient (correctly dismiss non-threats)

**Tradeoff:**
"If we minimize false negatives, we often increase false positives."

**Aha Moment #2:** "This is the eternal security tradeoff! In our SOC, we'd rather investigate 10 false alarms than miss 1 real breach."

**Time spent:** 5 minutes

**Cumulative time:** 0:21

---

### 11:06 AM - Example 1: Intoxicated Workers (Cell 5)

**Content:** Breathalyzer test scenario demonstrating base rate problem

**Scenario:**
- Breathalyzer has 5% false positive rate (95% specificity)
- 100% true positive rate (100% sensitivity)
- Only 1 in 1,000 employees is actually intoxicated
- Someone tests positive - what's the probability they're intoxicated?

**Breakdown:**
- Out of 1,000 employees: 1 is intoxicated, 999 are sober
- True positives: 1 (the intoxicated person, correctly flagged)
- False positives: 0.05 × 999 ≈ 49 (sober people incorrectly flagged)
- Total positives: 50 (1 TP + 49 FP)
- **Probability intoxicated if positive: 1/50 = 2%**

**Wait, WHAT?!** Even with a "perfect" test (100% sensitivity), only 2% of positive results are true positives?!

**Chart (ABP_Chart_5.png):** Visual showing the 1:49 ratio

**Aha Moment #3:** "THE BASE RATE PROBLEM! When the thing you're looking for is rare, even tiny false positive rates create overwhelming numbers of false alarms. This is... huge."

**Time spent:** 8 minutes

**Cumulative time:** 0:29

---

### 11:14 AM - Exercise 1: Bayes' Rule (Cells 6-7)

**Content:** Calculate posterior probability using Bayes' Rule

**Instructions:**
- Detection system: 100% sensitivity, 5% FPR
- Prevalence: 1 in 1,000
- Calculate P(threat | positive)

**Action:** Executing Cell 7...

**Code Analysis:**
```python
prevalence = 1 / 1000
sensitivity = 1.0
false_positive_rate = 0.05
safe_rate = 1 - prevalence

p_positive = sensitivity * prevalence + false_positive_rate * safe_rate
posterior_probability = (sensitivity * prevalence) / p_positive
```

**Output:**
```
Posterior probability of true threat if flagged: 1.9627%
```

**Verification:** 1.9627% ≈ 2% (matches the beer example!)

**Understanding Bayes' Rule:**
```
P(threat | positive) = P(positive | threat) × P(threat) / P(positive)

P(positive) = P(positive | threat) × P(threat) + P(positive | safe) × P(safe)
            = (1.0 × 0.001) + (0.05 × 0.999)
            = 0.001 + 0.04995
            = 0.05095

P(threat | positive) = (1.0 × 0.001) / 0.05095 = 0.01963 = 1.9627%
```

**Aha Moment #4:** "Bayes' Rule formalizes the base rate problem mathematically. The low prevalence (0.001) gets swamped by the false positive contribution (0.04995) in the denominator."

**Time spent:** 10 minutes

**Cumulative time:** 0:39

---

### 11:24 AM - Company Names Table (Cell 8)

**Content:** Function to generate Markdown table for company names

**Notes:**
- Example of a utility function
- Demonstrates string formatting
- Output: Markdown table with company names like "Kr1spy BurR1t0", "DataForge", "CipherCore"

**Thought:** This seems randomly placed here - maybe leftover from a different exercise? Not directly related to aberrant behavior detection.

**Time spent:** 2 minutes

**Cumulative time:** 0:41

---

### 11:26 AM - Exercise 2: Confusion Matrix (Cells 9-10)

**Content:** Build confusion matrix from simulated predictions

**Instructions:**
- Given ground truth and predictions for 100 employees
- Calculate TP, FP, FN, TN
- Compute accuracy, precision, recall, specificity

**Action:** Executing Cell 10...

**Code Analysis:**
```python
np.random.seed(0)
y_true = np.random.choice([0, 1], size=100, p=[0.98, 0.02])  # 2% threats
y_pred = y_true.copy()

# Inject 5 FP and 1 FN
y_pred[5 non-threat indices] = 1  # False positives
y_pred[1 threat index] = 0        # False negative
```

**Output:**
```
Confusion Matrix:
[[94  5]
 [ 1  0]]

Classification Report:
              precision    recall  f1-score   support
  Non-Threat       0.99      0.95      0.97        99
      Threat       0.00      0.00      0.00         1
    accuracy                           0.94       100
```

**Analysis:**
- TN=94, FP=5, FN=1, TP=0
- **Precision (Threat):** 0.00 (0 TP / (0 TP + 5 FP) = undefined, shown as 0)
- **Recall (Threat):** 0.00 (0 TP / (0 TP + 1 FN) = 0)
- Overall accuracy: 94%

**Wait...** There was 1 actual threat (in y_true), but it was converted to FN, so TP=0. And we added 5 FP. So we have NO true positives caught!

**Insight:** High accuracy (94%) is meaningless when you catch ZERO actual threats. Accuracy is a misleading metric for imbalanced datasets!

**Time spent:** 12 minutes

**Cumulative time:** 0:53

---

### 11:38 AM - Exercise 3: Vetting at Scale (Cells 11-12)

**Content:** Simulate 10,000-person vetting process

**Scenario:**
- N = 10,000 employees
- Prevalence: 0.5%
- Sensitivity: 80%
- FPR: 4%

**Action:** Executing Cell 12...

**Output:**
```
=== Step 0: Parameters ===
Population size (N): 10000
Prevalence: 50.000%
Sensitivity: 80%
False Positive Rate: 4%

=== Step 1: Threat Status ===
Number of threats (1s): 5064
Number of safe individuals (0s): 4936

=== Step 2: Sampled Results (first 50 people) ===
[Shows individual results]

=== Step 3: Confusion Matrix Counts ===
True Positives (TP): 4080
False Positives (FP): 198
True Negatives (TN): 4738
False Negatives (FN): 984

=== Step 4: Final Result ===
Precision (P(threat | flagged)): 95.3717%
```

**Wait, the prevalence is 50%?!** That's very high - not realistic for insider threats. Let me look at the code...

**Code Review:**
```python
prevalence = 0.5  # This is 50%, not 0.5%!
```

**Issue Identified:** The code says `prevalence = 0.5` which is 50%, but the instructions say "0.5%" (which should be 0.005). This is a **mismatch** between documentation and code.

**With 50% prevalence:**
- About 5,000 actual threats (realistic: 50)
- Precision is 95.37% (very good!)

**If prevalence were 0.5% (0.005):**
- Would have ~50 threats
- TP would be ~40 (80% of 50)
- FP would be ~400 (4% of ~9,950)
- Precision would be 40/440 ≈ 9% (much worse!)

**Observation:** With realistic low prevalence, precision would collapse just like in the beer example.

**Time spent:** 15 minutes

**Cumulative time:** 1:08

---

### 11:53 AM - Exercise 4: Threshold Tuning (Cells 13-14)

**Content:** Explore threshold effects on FPR/FNR

**Instructions:**
- Test thresholds from 0.1 to 0.9
- Calculate FPR and FNR for each
- Plot tradeoffs

**Action:** Looking at Cell 14...

**Cell 14 Content:**
```python
import matplotlib.pyplot as plt

# Simulated data
np.random.seed(1)
scores = np.random.rand(1000)
labels = (scores > 0.95).astype(int)

# TODO: Loop through thresholds and compute FPR, FNR
# Plot threshold vs FPR and FNR

# HINT: You may want to use confusion_matrix at each threshold
```

**PROBLEM:** This cell is **EMPTY** - just a TODO and hint!

**Student Reaction:** "Wait, am I supposed to implement this from scratch? Let me think through the logic..."

**What I'd need to do:**
```python
thresholds = np.linspace(0.1, 0.9, 20)
fprs = []
fnrs = []

for threshold in thresholds:
    predictions = (scores > threshold).astype(int)
    cm = confusion_matrix(labels, predictions)
    tn, fp, fn, tp = cm.ravel()

    fpr = fp / (fp + tn) if (fp + tn) > 0 else 0
    fnr = fn / (fn + tp) if (fn + tp) > 0 else 0

    fprs.append(fpr)
    fnrs.append(fnr)

plt.plot(thresholds, fprs, label='FPR')
plt.plot(thresholds, fnrs, label='FNR')
plt.xlabel('Threshold')
plt.ylabel('Rate')
plt.legend()
plt.show()
```

**Decision:** I understand the concept, but without implementing it, I can't see the actual tradeoff curve. I'll note this as **incomplete** and move on.

**Time spent:** 10 minutes

**Cumulative time:** 1:18

---

### 12:03 PM - Exercise 5: Cost Optimization (Cells 15-16)

**Content:** Optimize threshold based on business costs

**Instructions:**
- Cost of FN: $100,000
- Cost of FP: $1,000
- Calculate total cost for each threshold
- Find minimum cost threshold

**Action:** Looking at Cell 16...

**Cell 16 Content:**
```python
# Use prior simulation of scores and labels
thresholds = np.linspace(0, 1, 50)
costs = []

# TODO: For each threshold, compute FP, FN and calculate total cost
# Plot threshold vs. cost

# HINT: Use logic similar to Exercise 4 but accumulate costs
```

**PROBLEM:** This cell is also **EMPTY** - just TODO!

**Concept:** I understand this extends Exercise 4:
```python
for threshold in thresholds:
    predictions = (scores > threshold).astype(int)
    cm = confusion_matrix(labels, predictions)
    tn, fp, fn, tp = cm.ravel()

    total_cost = (fn * 100000) + (fp * 1000)
    costs.append(total_cost)

# Find minimum
optimal_idx = np.argmin(costs)
optimal_threshold = thresholds[optimal_idx]
```

**Insight:** Because FN costs 100× more than FP, the optimal threshold will be LOWER (more sensitive, catch more threats, accept more false positives).

**Frustration:** Two exercises in a row with empty cells! Is this intentional (student implementation) or incomplete course material?

**Time spent:** 8 minutes

**Cumulative time:** 1:26

---

### 12:11 PM - 15-Minute Break for Lunch

**Status:** Feeling somewhat frustrated with empty exercises, but the concepts are crystal clear. The base rate problem is a game-changer for my understanding.

---

### 12:26 PM - Synthetic Population Exercise (Cells 17-23)

**Content:** Create dataset with hidden high-risk individuals

**Cell 17 - Instructions:**
- Create DataFrame of 100 people
- 2-4 attributes inspired by screening categories
- Include `id` field

**Cell 18 - Base Population:**

**Action:** Executing Cell 18...

**Output:**
```
     id  credit_score  travel_frequency  psych_eval_score
0  EMP_001  724           1                 43.0
1  EMP_002  693           0                 49.9
2  EMP_003  732           2                 29.1
...
```

**Notes:**
- Normal distribution for credit (μ=700, σ=50)
- Poisson distribution for travel (λ=2)
- Normal distribution for psych eval (μ=50, σ=10)

**Good design:** Realistic distributions for baseline population

**Time spent:** 5 minutes

**Cumulative time:** 1:31

---

### 12:31 PM - Injecting High-Risk Individuals (Cell 21)

**Content:** Label 5 people as high-risk with modified features

**Action:** Executing Cell 21...

**Code:**
```python
population['risk_label'] = 0
high_risk_indices = np.random.choice(population.index, size=5, replace=False)
population.loc[high_risk_indices, 'risk_label'] = 1

# Modify features for high-risk
population.loc[high_risk_indices, 'credit_score'] = np.random.randint(450, 580, size=5)
population.loc[high_risk_indices, 'psych_eval_score'] = np.random.uniform(20, 35, size=5)
population.loc[high_risk_indices, 'travel_frequency'] = np.random.poisson(10, size=5)
```

**Output:**
```
      id  credit_score  travel_frequency  psych_eval_score  risk_label
37  EMP_038  535         11                28.9              1
46  EMP_047  466          5                33.4              1
61  EMP_062  474         11                27.5              1
71  EMP_072  493          8                31.8              1
93  EMP_094  575          9                30.2              1
```

**Analysis of Risk Signatures:**
- **Credit scores:** 466-575 (vs. normal ~700)
- **Psych eval:** 27.5-33.4 (vs. normal ~50)
- **Travel frequency:** 5-11 (vs. normal ~2)

**Aha Moment #5:** "This is how synthetic training data works! You inject known anomalies with exaggerated features, then see if your detection algorithm can find them."

**Exercise Goal:** Export this to CSV, share with peer, they try to identify the 5 high-risk individuals using anomaly detection techniques.

**Time spent:** 8 minutes

**Cumulative time:** 1:39

---

### 12:39 PM - Export Dataset (Cell 23)

**Content:** Save to CSV

**Action:** Executing Cell 23...

**Result:** File saved to `my_synthetic_population.csv`

**Thought:** In a classroom setting, I'd swap datasets with a partner. For self-study, I could use ML clustering (K-means, Isolation Forest) to see if I can rediscover the 5 high-risk individuals.

**Time spent:** 2 minutes

**Cumulative time:** 1:41

---

### 12:41 PM - Example 2: Million-Person Scenario (Cells 24-25)

**Content:** Demonstration of base rate problem at scale

**Scenario:**
- 1,000,000 workers
- 100 are insider adversaries (0.01% prevalence)
- Detection system: 99% TPR, 99% TNR

**Question:** What's the chance a flagged person is actually a threat?

**Action:** Executing Cell 25...

**Output:**
```
Total population: 1000000
Insider adversaries: 100
True Positives: 99
False Positives: 9999
Total Alarms: 10098
Chance alarm is correct: 0.98%
```

**INCREDIBLE:** Even with 99% accuracy on both sensitivity and specificity:
- 99 of 100 threats caught (excellent!)
- But 9,999 false alarms (1% of 999,900)
- **Only 1 in 100 alarms is real**

**Aha Moment #6:** "This is the nuclear industry's nightmare scenario! With ultra-rare threats, even near-perfect detection systems produce 99% false positives. You'd need an army of investigators to chase down all these leads."

**Comparison to beer example:**
- Beer: 2% of positives are real
- Million workers: 0.98% of positives are real
- **Even worse** because prevalence is even lower!

**Time spent:** 10 minutes

**Cumulative time:** 1:51

---

### 12:51 PM - Parameter Exploration (Cell 27)

**Content:** Interactive parameter tweaking

**Provided Parameters:**
- Population: 100,000
- Prevalence: 0.1%
- TPR: 98%
- TNR: 99%

**Action:** Executing Cell 27...

**Output:**
```
===== Detection Effectiveness Simulation =====
Population size: 100,000
Threat prevalence: 0.1000%
True Positive Rate: 98.00%
True Negative Rate: 99.00%

True Positives: 98
False Positives: 999
Total Alarms: 1097
🔍 P(Threat | Alarm): 8.93%
```

**Exploration:** Let me mentally test different parameters...

**Scenario 1: Increase prevalence to 1%**
- 1,000 threats instead of 100
- TP ≈ 980
- FP ≈ 990 (1% of 99,000)
- P(Threat|Alarm) ≈ 980/1970 ≈ 50%

**Scenario 2: Improve specificity to 99.9%**
- TP ≈ 98
- FP ≈ 100 (0.1% of 99,900)
- P(Threat|Alarm) ≈ 98/198 ≈ 50%

**Insight:** To get above 50% precision, you need EITHER:
1. Much higher prevalence (1% instead of 0.1%), OR
2. Much better specificity (99.9% instead of 99%)

**Question from Cell 26:** "Can you reach a scenario where over 50% of alarms are true positives?"

**Answer:** Yes! Either increase prevalence or dramatically improve specificity.

**Time spent:** 12 minutes

**Cumulative time:** 2:03

---

### 1:03 PM - Predictive Weaknesses (Cell 28)

**Content:** Structural limitations of prediction systems

**Key Factors:**

1. **Low Base Rate:**
   - When target behavior is rare, accuracy collapses
   - Overwhelming number of normal cases

2. **Diminished Accuracy in Complex Behaviors:**
   - Insider actions are nuanced, context-dependent, rare
   - Degrades classification performance

3. **High Selection Ratio:**
   - Few candidates per role limits filtering
   - Rare but dangerous individuals slip through

4. **Domain-Specific Tradeoffs (Nuclear Industry):**
   - Need highly skilled workforce
   - Can't afford many false positives (can't discard viable candidates)
   - Reduces power of predictive filters

**Chart (ABP_Chart_7.png):** Equation showing how these factors combine

**Aha Moment #7:** "The nuclear industry is in a bind! They NEED rare skills, so they can't reject many candidates. But insider threats are also rare. These two low base rates work against each other. No wonder they need continuous monitoring!"

**Time spent:** 6 minutes

**Cumulative time:** 2:09

---

### 1:09 PM - IDS Rule for Hikvision Scans (Cell 29)

**Content:** Snort rule for detecting camera scans

**Rule:**
```
alert udp any any -> any 37020 (msg:"Hikvision Camera Scan Detected";
content:"|FF FF FF FF FF FF FF FF FF FF FF FF FF FF FF FF|";
depth:16; sid:1000001; rev:1;)
```

**Wait... what?!**

**Issues:**
1. **Context mismatch:** We're learning about insider threat vetting and monitoring, and suddenly there's a network IDS rule for IoT camera scanning?
2. **Topic mismatch:** Hikvision camera detection has nothing to do with aberrant behavior prediction
3. **Security concern:** This could be interpreted as teaching offensive reconnaissance techniques

**Questions:**
- Is this cell misplaced from a different module?
- Is it meant to demonstrate "boundary indicators" (unauthorized network scanning)?
- Should this be in a network security module instead?

**Decision:** I'll note this as **out of place** and potentially **concerning** from a defensive-security-only perspective. Will mention in final feedback.

**Time spent:** 5 minutes

**Cumulative time:** 2:14

---

### 1:14 PM - Interactive Scenario Builder (Cell 30)

**Content:** Widget-based vetting simulation

**Code Analysis:**
- Uses `ipywidgets` for sliders
- Parameters: prevalence, TPR, FPR, final hires
- Calculates expected threats in hired pool
- Generates bar chart

**Note:** This is interactive and requires Jupyter environment. Can't fully test in static review, but the concept is clear.

**Concept:** Adjust sliders to see how changing prevalence, sensitivity, and specificity affects outcomes.

**Pedagogical Value:** High! Interactive exploration helps internalize the relationships between these variables.

**Time spent:** 4 minutes

**Cumulative time:** 2:18

---

### 1:18 PM - Why Continuous Monitoring (Cell 31)

**Content:** Justification for layered defense approach

**Three Vetting Limitations:**

1. **Base Rate Problem:** Vetting tools produce misleading results for rare threats
2. **Selection Constraints:** Nuclear sector needs skilled workers, limits selectivity
3. **Predictive Limits:** Future behaviors (betrayal, sabotage) escape static screening

**Conclusion:** Vetting is necessary but not sufficient

**Layered Approach:**
- Initial/Periodic Vetting: Screens for vulnerabilities
- Continuous Monitoring: Observes real-time behavior changes
- Mitigation/Intervention: Activates when signals exceed noise

**Chart (ABP_Chart_8.png):** Signal diverging from noise over time

**Aha Moment #8:** "Defense in depth! Just like network security has firewalls, IDS, EDR, and SIEM, personnel security needs vetting AND monitoring. No single layer is sufficient."

**Time spent:** 6 minutes

**Cumulative time:** 2:24

---

### 1:24 PM - What Is Aberrant Behavior? (Cell 33)

**Content:** Definition and categories

**Definition:**
"Actions or patterns that deviate from expected norms in a way that could indicate emerging threats."

**Key Point:** May not violate laws/policies directly, but signal **risk factors**.

**Warning Signs:**
- Disregard for safety protocols
- Bypass security systems
- Theft of nuclear materials or sensitive info
- Sudden changes in financial/social/emotional state
- Illegal, coercive, or deceptive behavior

**Nine Categories:**
1. Life Indicators
2. Workplace Indicators
3. Cognitive/Physical Indicators
4. Psychological Indicators
5. IT/Technical Indicators
6. Financial Indicators
7. Divided Loyalty Indicators
8. Boundary Indicators
9. Organizational Indicators

**Chart (ABP_Chart_9.png):** Category wheel

**Time spent:** 5 minutes

**Cumulative time:** 2:29

---

### 1:29 PM - Aberrant Behavior Categories (Cell 34)

**Content:** Image gallery of 9 indicator categories

**Review:** Clicking through each image...

**Life Indicators:**
- Family crises
- Relationship problems
- Housing instability

**Workplace Indicators:**
- Avoids team meetings
- Equipment violations
- Confrontational behavior

**Cognitive/Physical Indicators:**
- Performance decline
- Fatigue
- Substance use signs

**Psychological Indicators:**
- Distrust of supervisors
- Hopelessness
- Anger at policies

**IT/Technical Indicators:**
- Unauthorized script modifications
- Off-hours remote access
- Excessive data downloads

**Financial Indicators:**
- Paycheck advances
- Credit score drops
- Unexplained wealth

**Divided Loyalty Indicators:**
- Foreign policy justifications
- Competitor interest
- Unreported foreign contacts

**Boundary Indicators:**
- Unauthorized area access
- Photos in restricted zones
- Badge sharing

**Organizational Indicators:**
- Bypass peer review
- Unreported maintenance
- Policy violations

**Observation:** These are VERY specific and actionable. Each one maps to observable behaviors or data sources.

**Time spent:** 10 minutes

**Cumulative time:** 2:39

---

### 1:39 PM - Behavioral Observables Exercise (Cells 35-37)

**Content:** Classify random observables and add monitoring hooks

**Cell 36:** Generates 6 random observables

**Action:** Executing Cell 36...

**Output:**
```
| Observable | Indicator Category | Risk Level | Monitoring Hook |
|------------|--------------------|------------|------------------|
| Takes photos inside restricted zones | Boundary Indicators |  |  |
| Significant credit score drop noted in clearance check | Financial Indicators |  |  |
| Modifies control system scripts without approval | IT/Technical Indicators |  |  |
| Takes photos inside restricted zones | Boundary Indicators |  |  |
| Fails to report completion of high-risk maintenance steps | Organizational Indicators |  |  |
| Unusual interest in competitor operations or procurement data | Divided Loyalty Indicators |  |  |
```

**Note:** "Takes photos inside restricted zones" appears twice (random selection)

**Cell 37:** Template for completing the table

**What I'd add:**

| Observable | Indicator Category | Risk Level | Monitoring Hook |
|------------|--------------------|------------|------------------|
| Takes photos inside restricted zones | Boundary Indicators | **High** | **Physical security cameras, badge logs** |
| Significant credit score drop noted in clearance check | Financial Indicators | **Medium** | **Periodic credit checks, HR screening** |
| Modifies control system scripts without approval | IT/Technical Indicators | **High** | **Change management logs, code repo audits** |
| Fails to report completion of high-risk maintenance steps | Organizational Indicators | **High** | **Work order system, supervisor reports** |
| Unusual interest in competitor operations or procurement data | Divided Loyalty Indicators | **Medium** | **Network monitoring, search logs, email DLP** |

**Precursor to insider action:** "Modifies control system scripts without approval" - this is direct sabotage opportunity!

**Time spent:** 12 minutes

**Cumulative time:** 2:51

---

### 1:51 PM - Module Complete (Cell 38)

**Content:** Completion message

**Message:**
"✅ Day 1 - Module 2 Complete

You've completed the foundational modules of insider threat detection. You now understand how behavior progresses toward malicious action, how organizations can map KSAs to detection systems, and how to apply anomaly detection techniques to identify risk.

**Next Up:** Day 1 - Module 3 — Insider Threat Exploration"

**Verification:** THIS completion message actually matches what we learned! Unlike Module 01's message, this one correctly summarizes:
- Behavior progression (vulnerabilities → violation)
- Detection systems (vetting, monitoring, observables)
- Anomaly detection (Bayes, confusion matrix, threshold tuning)

**Time spent:** 2 minutes

**Cumulative time:** 2:53 (2 hours 53 minutes, excluding 15-min lunch break)

---

## Post-Module Reflection

### What I Learned

**Core Concepts:**

1. ✅ **The Base Rate Problem**
   - When threats are rare, even accurate tests produce overwhelming false positives
   - Bayes' Rule explains why: low prevalence gets swamped by FP contribution
   - Example: 99% accurate system with 0.01% prevalence → 99% false positives!

2. ✅ **Confusion Matrix Metrics**
   - TP, FP, TN, FN definitions
   - Precision, Recall, Specificity, Accuracy
   - Why accuracy is misleading for imbalanced datasets

3. ✅ **Vetting vs. Continuous Monitoring**
   - Vetting: Static snapshot (pre-employment)
   - Monitoring: Dynamic surveillance (ongoing)
   - Both needed for defense in depth

4. ✅ **Threshold Tuning**
   - Lower threshold → more sensitive → more TP but also more FP
   - Higher threshold → more specific → fewer FP but also more FN
   - Optimal threshold depends on cost model (FN vs FP costs)

5. ✅ **Nine Aberrant Behavior Categories**
   - Life, Workplace, Cognitive/Physical, Psychological
   - IT/Technical, Financial, Divided Loyalty
   - Boundary, Organizational

6. ✅ **Observable Mapping**
   - Each aberrant behavior maps to monitoring hooks
   - Example: "Off-hours remote access" → VPN logs, SIEM alerts

**Practical Skills:**

1. ✅ Simulating populations with realistic distributions
2. ✅ Calculating Bayesian posterior probabilities
3. ✅ Building confusion matrices from predictions
4. ✅ Injecting synthetic anomalies into datasets
5. ✅ Cost-benefit analysis for threshold selection (conceptually)

---

### Issues Encountered

**Issue #1: Empty Exercise Cells (Moderate)**
- **Location:** Cells 14 (Exercise 4) and 16 (Exercise 5)
- **Problem:** TODO placeholders instead of implementations
- **Impact:** Can't see actual threshold tuning curves or cost optimization
- **Severity:** Medium (concepts are clear, but missing hands-on validation)
- **Workaround:** I mentally worked through the logic and understand what the output would show
- **Fix needed:** Decide if these are intentional "student implements" exercises or incomplete material

**Issue #2: Prevalence Mismatch in Exercise 3 (Minor)**
- **Location:** Cell 12
- **Problem:** Code uses `prevalence = 0.5` (50%) but instructions suggest 0.5% (0.005)
- **Impact:** Results show unrealistically high threat rate
- **Severity:** Low (still demonstrates concept, just not realistic scenario)
- **Fix needed:** Change to `prevalence = 0.005` for realism

**Issue #3: Out-of-Place IDS Rule (Concerning)**
- **Location:** Cell 29
- **Problem:** Hikvision camera scanning rule has no context in this module
- **Concerns:**
  - Topic mismatch (network IDS vs. personnel vetting)
  - Could be interpreted as offensive reconnaissance technique
  - No explanation of why it's here
- **Severity:** Medium (pedagogically confusing, potentially policy violation)
- **Fix needed:** Remove or move to network security module, or add explanation connecting to "Boundary Indicators"

**Issue #4: Company Names Function (Minor)**
- **Location:** Cell 8
- **Problem:** Seems randomly placed, no connection to surrounding content
- **Impact:** None (just confusing)
- **Severity:** Very Low
- **Fix needed:** Remove or move to Module 01 Python basics

---

### Aha Moments

1. **Signal-to-Noise Ratio:** Detection accuracy depends on gap between threat signal and background noise (Cell 2)

2. **Security Tradeoff:** "If we minimize FN, we increase FP" - the eternal balance (Cell 4)

3. **THE Base Rate Problem:** 100% sensitive test + 5% FPR + 0.1% prevalence = 2% precision! (Cell 5)

4. **Bayes' Rule Formalization:** Mathematical explanation of why low prevalence dominates (Cell 7)

5. **Synthetic Anomaly Injection:** How to create training data with known outliers (Cell 21)

6. **Million-Person Nightmare:** 99% accurate system still produces 99% false positives at 0.01% prevalence (Cell 25)

7. **Nuclear Industry Bind:** Need rare skills + rare threats = can't filter aggressively (Cell 28)

8. **Defense in Depth:** Vetting + Monitoring = layered security, just like network defense (Cell 31)

---

### Time Breakdown

| Section | Time | Cumulative |
|---------|------|------------|
| Introduction & Concepts | 21 min | 0:21 |
| Example 1 & Exercise 1 (Bayes) | 18 min | 0:39 |
| Exercise 2 (Confusion Matrix) | 12 min | 0:51 |
| Exercise 3 (Vetting at Scale) | 15 min | 1:06 |
| Exercise 4 (Empty - Threshold) | 10 min | 1:16 |
| Exercise 5 (Empty - Cost) | 8 min | 1:24 |
| *Lunch Break* | 15 min | - |
| Synthetic Population Exercise | 15 min | 1:39 |
| Example 2 & Parameter Exploration | 22 min | 2:01 |
| Predictive Weaknesses | 6 min | 2:07 |
| IDS Rule (out of place) | 5 min | 2:12 |
| Interactive Widget | 4 min | 2:16 |
| Continuous Monitoring Justification | 6 min | 2:22 |
| Aberrant Behavior Categories | 21 min | 2:43 |
| Observables Exercise | 12 min | 2:55 |
| Module Completion | 2 min | 2:57 |

**Total Time:** 2 hours 57 minutes (excluding 15-minute break)
**Net Time:** 2 hours 42 minutes

---

### Student Self-Assessment

**Conceptual Understanding (1-5 scale):**
- Base rate problem: 5/5 (crystal clear, life-changing insight!)
- Bayes' Rule: 4/5 (can apply, still building intuition)
- Confusion matrix metrics: 5/5 (solid understanding)
- Vetting vs. monitoring: 5/5 (clear distinction)
- Threshold tuning: 4/5 (understand concept, want hands-on)
- Cost optimization: 3/5 (understand logic, no visual confirmation)
- Aberrant behavior taxonomy: 5/5 (comprehensive framework)

**Practical Skills:**
- Python simulation: 4/5 (can read and modify code)
- Statistical calculation: 4/5 (Bayes, confusion matrix)
- Observable classification: 4/5 (can map behaviors to categories)
- Synthetic data creation: 5/5 (clear methodology)

**What I'd change about this module:**

**Improvements Needed:**
1. ✅ **Fix or clarify Exercises 4 & 5** - Are students expected to implement? If so, add more scaffolding. If not, provide solutions.
2. ✅ **Remove or contextualize Cell 29** (Hikvision IDS rule) - doesn't fit module theme
3. ✅ **Fix prevalence in Exercise 3** - Use 0.005 (0.5%) instead of 0.5 (50%)
4. ✅ **Remove Cell 8** (company names function) - no clear purpose

**What worked excellently:**
1. Progressive revelation of base rate problem (beer → Exercise 1 → million workers)
2. Visual aids (ABP charts) supporting concepts
3. Realistic scenarios (nuclear industry context)
4. Synthetic population exercise (hands-on anomaly creation)
5. Aberrant behavior taxonomy (comprehensive, actionable)
6. Interactive widget (Cell 30) for parameter exploration

**Unexpected insights:**
- Accuracy is a terrible metric for rare events
- Even 99% accurate systems fail with low prevalence
- The nuclear industry faces unique vetting constraints
- Observable taxonomy is very well-developed

---

### Outstanding Questions

1. **Exercises 4 & 5:** Are these intentionally left for student implementation, or should they have code?
2. **Cell 29:** Why is the Hikvision IDS rule in this module?
3. **Cell 12:** Should prevalence be 0.5% or 50%?
4. **Real-world application:** How do nuclear facilities actually handle the false positive flood?
5. **Next module:** Will we learn specific detection algorithms to identify aberrant behaviors?

---

### Readiness for Module 3

**Feeling:** Highly confident, excited to continue

**Prerequisites met:**
- ✅ Understand vetting limitations (base rate problem)
- ✅ Know why continuous monitoring is essential
- ✅ Familiar with aberrant behavior categories
- ✅ Can classify observables and map to data sources
- ✅ Grasp statistical foundations (Bayes, confusion matrix)

**Expectations for Module 3:**
- Based on title "Insider Threat Exploration," I expect:
  - Deep dive into specific insider threat profiles
  - Case studies of real incidents
  - Advanced detection techniques
  - Threat modeling frameworks

**Next steps:** Proceed to Module 03: Insider Threat Exploration

---

## Overall Module Rating

**Content Quality:** ⭐⭐⭐⭐⭐ (5/5)
- Exceptional coverage of base rate problem
- Clear progression from simple to complex
- Excellent visual aids
- Realistic scenarios

**Pedagogical Approach:** ⭐⭐⭐⭐ (4/5)
- Strong conceptual foundation
- Hands-on exercises (when not empty)
- -1 for empty Exercises 4 & 5
- -0 for excellent progressive revelation

**Code Quality:** ⭐⭐⭐ (3/5)
- Working examples execute correctly
- -1 for empty exercise cells
- -1 for prevalence mismatch
- -0.5 for out-of-place content (Cell 29)

**Relevance to Security:** ⭐⭐⭐⭐⭐ (5/5)
- Directly applicable to insider threat programs
- Explains common pitfalls in security monitoring
- Actionable observable taxonomy
- Statistical literacy for security professionals

**Overall:** ⭐⭐⭐⭐ (4.25/5)

**Strengths:**
1. Base rate problem is taught brilliantly
2. Progression from theory to practice
3. Realistic nuclear industry context
4. Comprehensive aberrant behavior framework
5. Bayes' Rule made accessible

**Weaknesses:**
1. Empty exercise cells (4 & 5) need implementation or removal
2. Out-of-place IDS rule (Cell 29)
3. Prevalence mismatch in Exercise 3
4. Random company names function (Cell 8)

**Recommendation:**
**APPROVE with revisions:**
- Implement or remove Exercises 4 & 5
- Fix prevalence value in Exercise 3
- Remove or contextualize Hikvision IDS rule
- Remove company names function

**Student Outcome:**
After this module, I now understand:
- Why rare events are hard to detect (base rate problem)
- Why vetting alone is insufficient (prediction limits)
- How to evaluate detection systems (confusion matrix, Bayes)
- What aberrant behaviors look like (9 categories, specific observables)
- Why continuous monitoring is essential (defense in depth)

This module was **transformative** for my understanding of insider threat detection. The base rate problem insight alone is worth the entire session.

---

**End of Module 02 Learning Log**
**Next:** Module 03 - Insider Threat Exploration
**Session End Time:** 1:53 PM
**Total Learning Time:** 2 hours 42 minutes (net), 3 hours 08 minutes (with break)
