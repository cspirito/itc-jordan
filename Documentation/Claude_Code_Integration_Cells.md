# Claude Code Integration - Ready-to-Insert Cells

**Created:** 2025-10-19
**Purpose:** Complete cells for Dual-Assistant Learning Pattern (#1) and Alternative Solutions Lab (#3)

---

## Module 01: Dual-Assistant Learning Pattern

**Location:** Insert after Cell 18 (Copilot introduction)
**Estimated time:** 10 minutes for students
**Learning outcome:** Students understand when to use Copilot vs Claude Code

### Cell 19 (NEW - Markdown):

```markdown
## 🤖 Dual-Assistant Learning: When to Use Copilot vs. Claude Code

You've just seen GitHub Copilot in action for code generation. Now let's understand when to use **Copilot** vs. **Claude Code**, and how to use them together effectively.

### Tool Selection Matrix

| Task | Use Copilot ✓ | Use Claude Code ✓ |
|------|---------------|-------------------|
| **Fast code completion while typing** | ✓ | |
| **Writing boilerplate code** | ✓ | |
| **Common patterns (loops, pandas operations)** | ✓ | |
| **Deep explanations of complex code** | | ✓ |
| **Debugging weird errors** | | ✓ |
| **Exploring alternative approaches** | | ✓ |
| **Connecting security concepts to code** | | ✓ |
| **Multi-file analysis** | | ✓ |
| **Investigation planning & coaching** | | ✓ |
| **Code review and quality improvement** | | ✓ |

### Key Differences

**GitHub Copilot:**
- Inline suggestions as you type
- Best for "I know what I want to do, just need the syntax"
- Fast, context-aware completions
- Great for repetitive code patterns

**Claude Code:**
- Conversational assistant in sidebar
- Best for "I need to understand this" or "What's the best approach?"
- Explains WHY, not just WHAT
- Can read multiple files and understand relationships
- Helps with investigation strategy and security thinking

### Best Practice: Use Them Together!

1. **Start with Copilot** for quick implementation
2. **Use Claude Code** to validate, explain, and improve
3. **Iterate** based on Claude's suggestions
```

---

### Cell 20 (NEW - Markdown):

```markdown
### 🧪 Dual-Tool Exercise: Parse the Modbus Log

Let's practice using both tools on a real task. You'll use **Copilot to generate code** and **Claude Code to explain and improve it**.

**Scenario:** You need to extract unauthorized access attempts from the Modbus log you generated earlier.

#### Step 1: Use GitHub Copilot (2 minutes)

In a new code cell below, start typing this comment and let Copilot complete it:

```python
# Filter the enriched dataframe to find all WARNING level entries from the unauthorized source
unauthorized =
```

**Copilot should suggest something like:**
```python
df_enriched[df_enriched['level'] == 'WARNING']
```

Accept the suggestion and run the cell.

---

#### Step 2: Use Claude Code (3 minutes)

Now use Claude Code to:
1. **Explain the code**: Ask Claude to explain how the filtering works
2. **Identify edge cases**: Ask what could go wrong with this approach
3. **Suggest improvements**: Ask for a more robust solution

**Example prompts to try:**

**Prompt 1 - Explanation:**
```
Explain this pandas filtering code like I'm a security analyst:
df_enriched[df_enriched['level'] == 'WARNING']

What is it doing and why does it work?
```

**Prompt 2 - Edge Cases:**
```
What edge cases might this filtering approach miss?
Consider:
- Case sensitivity
- Missing data
- Multiple filtering criteria
```

**Prompt 3 - Improvement:**
```
I'm filtering Modbus logs to find unauthorized access attempts.
Current code: df_enriched[df_enriched['level'] == 'WARNING']

Show me a more robust version that:
- Handles case-insensitive matching
- Filters by both level AND source IP (192.168.1.100)
- Handles missing values gracefully
```

---

#### Step 3: Reflect (2 minutes)

Answer these questions in a markdown cell:

1. **Which tool was faster for initial code generation?**
2. **Which tool helped you understand WHY the code works?**
3. **When would you use each tool in your actual security analysis work?**

**Your Reflection:**
(Add your thoughts here)
```

---

### Cell 21 (NEW - Markdown):

```markdown
### 💡 Key Takeaway: Complementary Strengths

**Copilot** = Speed and Syntax
**Claude Code** = Understanding and Strategy

**Real-world workflow:**
1. Type a comment describing what you need → Copilot suggests code
2. Run the code and observe results
3. If confused or blocked → Ask Claude Code for explanation/alternatives
4. Implement improved solution → Use Copilot for faster typing
5. Repeat until optimal

**Think of it as:**
- **Copilot**: Your fast typing assistant
- **Claude Code**: Your experienced analyst mentor

Throughout this course, you'll see **🤖 Claude Code Integration** boxes suggesting when to use Claude for deeper learning.
```

---

## Module 02: Dual-Assistant Learning Pattern

**Location:** Insert after Exercise 5 (Cost Optimization) - around Cell 16
**Estimated time:** 8 minutes for students
**Learning outcome:** Apply dual-tool pattern to statistical code

### New Cell (Markdown):

```markdown
### 🤖 Dual-Tool Practice: Cost Calculation Code

Let's apply the Copilot + Claude Code workflow to the cost optimization problem.

#### Step 1: Use Copilot to Generate (2 minutes)

Create a new function that calculates total cost given:
- Number of false positives
- Number of false negatives
- Cost per FP ($1,000)
- Cost per FN ($100,000)

Start typing this and let Copilot complete:

```python
def calculate_security_cost(false_positives, false_negatives):
    # Calculate total cost of false positives and false negatives
```

#### Step 2: Use Claude Code to Explain (3 minutes)

Ask Claude to explain the statistical reasoning:

**Prompt:**
```
I have this cost function for insider threat detection:
[paste your function]

Explain:
1. Why do false negatives cost 100× more than false positives?
2. How does this cost ratio affect the optimal threshold?
3. When would I adjust these cost ratios in a real SOC?
```

#### Step 3: Explore Alternatives with Claude (3 minutes)

Ask Claude about alternative cost models:

**Prompt:**
```
My current cost model uses fixed costs ($1K FP, $100K FN).

Show me:
1. A time-based cost model (costs increase over time)
2. A severity-weighted model (not all FNs are equal)
3. Which is more realistic for insider threat detection?
```

**Key Insight:** Copilot gave you the code fast. Claude Code helped you understand the **why** and explore **what-if scenarios** that improve your detection strategy.
```

---

## Module 03: Dual-Assistant Learning Pattern

**Location:** Insert after Challenge 1.1.2 (Session Lengths) - around Cell 18
**Estimated time:** 10 minutes for students
**Learning outcome:** Understand temporal pandas operations with dual tools

### New Cell (Markdown):

```markdown
### 🤖 Dual-Tool Deep Dive: Understanding `shift()` for Temporal Analysis

Challenge 1.1.2 introduced the powerful `.shift()` function. Let's use both tools to master it.

#### Step 1: Copilot Helps You Write (2 minutes)

Try generating similar code for device events. Start typing:

```python
# Create a new column 'next_device_event' by shifting the device activity column
device_df['next_event'] =
```

Let Copilot complete the shift operation.

#### Step 2: Claude Code Explains WHY (4 minutes)

Ask Claude to explain the shift operation in depth:

**Prompt:**
```
Explain this pandas code like I'm a security analyst learning temporal analysis:

logon_pairs['next_event'] = logon_pairs['activity'].shift(-1)
logon_pairs['next_time'] = logon_pairs['date'].shift(-1)

Focus on:
1. What does shift(-1) actually do to the data?
2. Why is this useful for pairing Logon → Logoff events?
3. What edge cases should I worry about?
4. Draw a simple example with 3 rows of data showing before/after shift
```

#### Step 3: Claude Identifies Edge Cases (4 minutes)

Ask Claude about potential problems:

**Prompt:**
```
My session length code assumes the next Logoff belongs to the previous Logon:

valid_sessions = logon_pairs[
    (logon_pairs['activity'] == 'Logon') &
    (logon_pairs['next_event'] == 'Logoff') &
    (logon_pairs['user'] == logon_pairs['user'].shift(-1))
]

What could go wrong? Consider:
- Users with concurrent sessions on different PCs
- Missing Logoff events
- Out-of-order timestamps
- Multiple users in the same DataFrame

Show me a more robust version.
```

**Learning Point:** Copilot wrote the code fast, but **Claude Code revealed critical edge cases** that could cause false positives in real investigations!
```

---

## Module 03: Alternative Solutions Lab

**Location:** Insert after Challenge 1.1.4 (Suspicious Logon Gaps) - around Cell 22
**Estimated time:** 12 minutes for students
**Learning outcome:** Explore multiple anomaly detection approaches

### New Cell (Markdown):

```markdown
### 🔍 Alternative Solutions Lab: Better Anomaly Detection for Logon Gaps

Challenge 1.1.4 used **3-sigma outlier detection** to find suspicious logon gaps. You discovered it flagged many **false positives** (weekend gaps).

Let's use Claude Code to explore alternative approaches that might work better.

---

#### The Problem with 3-Sigma

```python
# Your current approach:
logon_df['is_outlier_gap'] = logon_df['gap_hours'] > (logon_df['avg_gap'] + 3 * logon_df['std_gap'])
```

**Issue:** Legitimate weekend gaps (Friday 6pm → Monday 7am = 65 hours) get flagged as suspicious.

---

#### 🤖 Exploration with Claude Code (12 minutes)

**Task:** Ask Claude to show you **3 alternative anomaly detection methods** and explain when each is better.

**Prompt Template:**
```
I'm detecting suspicious logon gaps using 3-sigma outlier detection:

[paste your code from Challenge 1.1.4]

The problem: It flags legitimate weekend gaps (65+ hours) as suspicious.

Show me 3 alternative approaches:
1. Percentile-based (e.g., 95th percentile threshold)
2. IQR (Interquartile Range) method
3. Day-of-week aware detection (different thresholds for weekday vs weekend)

For each approach:
- Provide working Python code
- Explain when it's better than 3-sigma
- Show how it handles the weekend gap problem
- Discuss trade-offs (false positives vs false negatives)
```

---

#### Discussion Questions (Answer in Markdown)

After seeing Claude's alternatives:

1. **Which approach would you deploy in a production SOC? Why?**

2. **What's the trade-off between:**
   - Simple approach (3-sigma) = easy to explain, but more false positives
   - Complex approach (day-aware) = fewer false positives, harder to maintain

3. **How would you validate which method works best?**
   - Hint: Use labeled data with known insider threats

4. **What other context could reduce false positives?**
   - Examples: Job role (IT staff work odd hours), on-call schedules, project deadlines

---

#### 💡 Key Insight: Multiple Solutions Exist

There's rarely ONE right answer in security analysis. The "best" approach depends on:
- Your tolerance for false positives (SOC alert fatigue)
- Your tolerance for false negatives (missed threats)
- Available context (HR data, shift schedules)
- Explainability requirements (can you justify alerts to investigators?)

**Claude Code helps you explore the solution space** before committing to production.
```

---

## Module 05: Alternative Solutions Lab

**Location:** Insert after Step 4 (Feature Selection) - around Cell 15
**Estimated time:** 15 minutes for students
**Learning outcome:** Learn automated feature selection methods

### New Cell (Markdown):

```markdown
### 🔍 Alternative Solutions Lab: Automated Feature Selection Methods

You just manually selected 3 features based on **domain knowledge**:
- `file_exfil`, `usb_inserted`, `sensitive_file_access`

This works great when you understand the threat, but what if you're exploring **new attack patterns**?

Let's use Claude Code to explore **automated feature selection** methods.

---

#### Your Manual Selection Rationale

You chose features that directly indicate **Malicious Action** (final insider threat stage):
- File exfiltration = data theft
- USB usage = physical exfiltration vector
- Sensitive file access = reconnaissance or theft

**Question:** How do you know these are the BEST 3 out of 8 features?

---

#### 🤖 Exploration with Claude Code (15 minutes)

**Task:** Ask Claude to show you **3 automated feature selection methods** and compare to your manual selection.

**Prompt Template:**
```
I have 8 binary features for insider threat detection:
- unusual_hours
- badge_tailgate
- file_exfil
- usb_inserted
- large_print_jobs
- multiple_logon_failures
- sensitive_file_access
- unapproved_software_use

I manually selected: file_exfil, usb_inserted, sensitive_file_access

Show me 3 automated feature selection methods:

1. **Correlation-based selection**
   - Find features most correlated with insider_threat label
   - Show correlation matrix
   - Recommend top 3 features

2. **Mutual Information**
   - Information gain approach
   - Which features provide most information about the label?
   - Rank all 8 features by mutual information score

3. **LASSO Regularization**
   - Automatic feature selection via L1 penalty
   - Which features does LASSO keep when you force sparsity?

For each method:
- Provide working scikit-learn code
- Show which 3 features it would select
- Explain when to use this method vs manual selection
- Compare results to my manual selection
```

---

#### Expected Claude Output Structure

Claude should provide something like:

**Method 1: Correlation-based**
```python
# Code to compute correlation with label
# Top 3: file_exfil (0.85), sensitive_file_access (0.72), usb_inserted (0.68)
```

**Method 2: Mutual Information**
```python
from sklearn.feature_selection import mutual_info_classif
# Top 3 might differ!
```

**Method 3: LASSO**
```python
from sklearn.linear_model import LogisticRegressionCV
# L1 penalty automatically zeros out weak features
```

---

#### Discussion Questions (Answer in Markdown)

1. **Did automated methods agree with your manual selection?**
   - If yes: Great! Your domain knowledge aligns with statistical patterns
   - If no: Which features did automation prefer? Why might that be?

2. **When would you trust automated selection over manual?**
   - New attack types you don't understand yet?
   - Exploring large feature spaces (50+ features)?

3. **When would you trust manual selection over automated?**
   - Regulatory requirements (must monitor specific behaviors)?
   - Explainability (need to justify to non-technical stakeholders)?

4. **Best approach for production insider threat systems?**
   - Hybrid: Start with domain knowledge, validate with automated methods
   - Use automated methods to discover new patterns
   - Always interpret results with security expertise

---

#### 💡 Key Insight: Automation Enhances, Doesn't Replace Expertise

**Manual selection** brings:
- Domain knowledge
- Threat model understanding
- Regulatory compliance

**Automated selection** brings:
- Discovery of non-obvious patterns
- Statistical validation
- Scalability to large feature spaces

**Best practice:** Use both! Let automation challenge your assumptions.
```

---

## Module 06: Alternative Solutions Lab

**Location:** Insert after timeline reconstruction - around Cell 18 (after building the behavioral timeline)
**Estimated time:** 12 minutes for students
**Learning outcome:** Explore visualization alternatives for timeline data

### New Cell (Markdown):

```markdown
### 🔍 Alternative Solutions Lab: Timeline Visualization Approaches

You just built a behavioral timeline using pandas DataFrame display. This works, but **investigators often need interactive, visual timelines** for faster pattern recognition.

Let's use Claude Code to explore **alternative timeline visualization methods**.

---

#### Your Current Approach: DataFrame Display

```python
# Current timeline (simplified)
timeline_df[['timestamp', 'event_type', 'stage', 'description']]
```

**Pros:**
- Simple, no extra libraries
- Easy to filter and sort
- Works in Jupyter

**Cons:**
- Not visual (hard to see temporal patterns)
- Not interactive (can't zoom, filter dynamically)
- Doesn't show event duration or relationships

---

#### 🤖 Exploration with Claude Code (12 minutes)

**Task:** Ask Claude to show you **3 alternative visualization approaches** for behavioral timelines.

**Prompt Template:**
```
I have a behavioral timeline DataFrame for insider threat analysis:

Columns: timestamp, user_id, event_type, stage, description
Example events:
- 2025-03-21 06:52:00, logon, Opportunity
- 2025-03-21 07:15:00, usb_insert, Catalyst
- 2025-03-21 08:30:00, file_access, Malicious Action

Show me 3 alternative visualization approaches:

1. **Plotly Interactive Timeline**
   - Hover to see event details
   - Zoom and pan
   - Color-coded by insider threat stage

2. **Gantt Chart**
   - Show event duration (if available)
   - Useful for session-based events
   - Visual stage progression

3. **Event Sequence Diagram**
   - Like a flowchart showing event relationships
   - Useful for causal analysis
   - Can show branching paths

For each approach:
- Provide working Python code using the timeline DataFrame
- Show example output or describe what it looks like
- Explain when this visualization is better than DataFrame display
- Discuss trade-offs (complexity, interactivity, clarity)
```

---

#### Expected Claude Output Structure

**Method 1: Plotly Timeline**
```python
import plotly.express as px
# Interactive timeline with color-coded stages
# Hover shows full event details
```

**Method 2: Matplotlib Gantt**
```python
import matplotlib.pyplot as plt
# Horizontal bars showing event duration
# Y-axis = event type, X-axis = time
```

**Method 3: NetworkX Sequence**
```python
import networkx as nx
# Nodes = events, Edges = temporal relationships
# Useful for causality analysis
```

---

#### Discussion Questions (Answer in Markdown)

1. **Which visualization would you use for:**
   - **Initial investigation** (need to see everything quickly)?
   - **Executive briefing** (need clarity, not complexity)?
   - **Deep dive analysis** (need interactivity, zooming)?

2. **What if you had 1,000 events instead of 20?**
   - Which visualizations scale better?
   - How would you handle information overload?

3. **How would you enhance timeline visualizations with:**
   - Risk scores (color intensity)?
   - Correlation with external events (holidays, org announcements)?
   - Comparison of multiple users side-by-side?

4. **Production SOC requirements:**
   - What if analysts need to export timelines for reports?
   - What if timelines need to update in real-time?
   - What if you need to annotate events during investigation?

---

#### 💡 Key Insight: Visualization Drives Investigation Speed

**DataFrame display** = Good for data validation, poor for pattern recognition

**Visual timelines** = Good for:
- Spotting unusual gaps or clusters
- Seeing stage progression (Opportunity → Catalyst → Action)
- Identifying temporal correlations
- Communicating findings to non-technical stakeholders

**Interactive timelines** = Essential for:
- Large-scale investigations (100+ events)
- Multi-user comparison
- Real-time monitoring
- Collaborative analysis

**Claude Code helps you choose the right visualization** for your investigation needs.
```

---

## Implementation Checklist

### Module 01: Dual-Assistant Learning Pattern
- [ ] Insert Cell 19 (comparison table) after current Cell 18
- [ ] Insert Cell 20 (dual-tool exercise) after new Cell 19
- [ ] Insert Cell 21 (key takeaway) after new Cell 20
- [ ] Test: Students can complete Modbus filtering exercise in ~10 minutes
- [ ] Verify: Cell numbers adjust correctly

### Module 02: Dual-Assistant Learning Pattern
- [ ] Insert new cell after Exercise 5 (Cell 16)
- [ ] Test: Cost calculation exercise works
- [ ] Verify: Students understand cost ratio reasoning

### Module 03: Dual-Assistant Learning Pattern
- [ ] Insert new cell after Challenge 1.1.2 (Cell 18)
- [ ] Test: shift() explanation exercise
- [ ] Verify: Edge cases are clear

### Module 03: Alternative Solutions Lab
- [ ] Insert new cell after Challenge 1.1.4 (Cell 22)
- [ ] Test: Students can explore 3 alternative methods
- [ ] Verify: Discussion questions prompt reflection

### Module 05: Alternative Solutions Lab
- [ ] Insert new cell after Step 4 feature selection (Cell 15)
- [ ] Test: Automated feature selection methods work
- [ ] Verify: Comparison to manual selection is clear

### Module 06: Alternative Solutions Lab
- [ ] Insert new cell after timeline reconstruction (Cell 18)
- [ ] Test: Visualization alternatives are clear
- [ ] Verify: Students understand use cases for each

---

## Testing Protocol

For each integration:

1. **Student Perspective Test:**
   - Can a student complete the exercise in estimated time?
   - Are Claude Code prompts clear and actionable?
   - Do discussion questions prompt reflection?

2. **Technical Validation:**
   - Do code examples execute without errors?
   - Are package dependencies available (plotly, sklearn)?
   - Do visualizations render correctly?

3. **Learning Outcome Verification:**
   - Can students articulate when to use each tool?
   - Do students explore alternatives independently?
   - Is critical thinking about trade-offs demonstrated?

---

## Estimated Total Time Investment

**Creation:** 2 hours (already done - this document!)
**Implementation:** 2-3 hours (insert cells, test notebooks)
**Validation:** 1 hour (run through as student)
**Total:** ~5 hours for complete integration

**Student Impact:** +60 minutes of learning time across entire course
**Value:** Teaches tool selection, exploration mindset, critical thinking

---

**Status:** ✅ Ready for implementation
**Next Step:** Insert cells into notebooks and test
