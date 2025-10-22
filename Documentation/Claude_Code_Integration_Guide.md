# Claude Code Integration Guide for Insider Threat Analysis Course

**Version:** 1.0
**Date:** 2025-10-17
**Course Duration:** 16 hours (4+4+4+4 hours across 3 days)

## Executive Summary

This guide provides creative strategies for integrating Claude Code into the Insider Threat Analysis training course. Since teaching AI assistant use is an explicit learning objective and the audience has mixed security/programming backgrounds, these approaches leverage Claude Code's strengths for debugging, deep explanations, alternative approaches, and analyst workflow coaching.

---

## Student Context

- **Background:** Mixed cybersecurity engineers/scientists and nuclear engineers/scientists working on infrastructure security
- **Skill Level:** Varied experience in both security and programming
- **Learning Objectives:** Practical Python skills, AI assistant usage (Claude & Copilot), data science techniques applied to insider threat and behavioral analysis
- **Primary Tools:** Jupyter Notebooks in VS Code with Copilot integration

---

## High-Impact Integration Ideas

### 1. Dual-Assistant Learning Pattern (Teach Tool Selection)

**Concept:** Explicitly teach students when to use each AI tool based on the task.

**Implementation:**
- Create clear guidance differentiating Copilot vs. Claude Code
- Design exercises that deliberately use both tools for different purposes

**Tool Selection Matrix:**

| Task | Use Copilot | Use Claude Code |
|------|-------------|-----------------|
| Quick code completion | ✓ | |
| Writing boilerplate | ✓ | |
| Familiar patterns | ✓ | |
| Deep explanations | | ✓ |
| Debugging complex issues | | ✓ |
| Alternative approaches | | ✓ |
| Bridging security concepts to code | | ✓ |
| Multi-file understanding | | ✓ |
| Analyst workflow coaching | | ✓ |

**Example Exercise Addition:**

```markdown
### ✏️ Exercise 1.2: Parse the Modbus Log (Dual-Tool Practice)

**Step 1:** Use GitHub Copilot to generate the initial regex parser for Modbus logs
- Start typing: `pattern = re.compile(r"...`
- Accept Copilot's suggestion

**Step 2:** Use Claude Code to:
- Explain what each part of the regex does
- Identify edge cases the regex might miss
- Suggest improvements for malformed log entries

**Step 3:** Reflect
- Which tool was more helpful for which part?
- When would you use each tool in real analysis work?
```

---

### 2. Structured Debugging Checkpoints (Addresses Mixed Skill Levels)

**Concept:** Provide intentionally buggy code that students must debug using Claude Code as a teaching assistant.

**Why This Works:**
- Helps struggling students catch up
- Teaches debugging skills to everyone
- Makes errors a learning opportunity
- Models real-world analyst troubleshooting

**Implementation Pattern:**

```markdown
### 🐛 Debugging Checkpoint: Logon Session Merger

The code below attempts to merge logon events with device events, but produces unexpected results:

```python
# Buggy code provided
df_merged = df_logon.merge(df_device, on='user_id')
# Results in duplicate rows!
```

**Your Task:**
1. Run the code and observe the problem
2. Use Claude Code to help diagnose the issue:
   - Describe the expected vs. actual output
   - Ask Claude to explain why duplicates appear
   - Request multiple fix approaches
3. Implement the fix
4. Document: What was the root cause? How would you prevent this in future?

**Hint:** Consider temporal relationships between events.
```

**Suggested Debugging Checkpoints:**
- Module 2: Off-by-one error in timestamp filtering
- Module 3: Type mismatch in pandas merge (string vs. int user_id)
- Module 4: Incorrect psychometric clustering (wrong normalization)
- Module 5: Feature engineering bug (NaN handling)
- Module 6: Timeline reconstruction with missing events

---

### 3. Alternative Solutions Lab (After Each Module)

**Concept:** After solving a problem one way, use Claude to explore alternative approaches and trade-offs.

**Implementation:**

```markdown
### 🔍 Explore with Claude: Alternative Approaches

You just solved the log enrichment problem using pandas `.merge()`.

**5-Minute Exploration:**
Use Claude Code to show you:
1. An alternative using `.join()`
2. A SQL-style approach with comparison
3. Trade-offs for datasets with 1M+ rows

**Prompt Template:**
```
I solved this log enrichment problem with the following approach:
[paste your code]

Show me 2 alternative approaches for the same task and explain:
- When each approach is better
- Performance implications for large datasets
- Code readability trade-offs
```

**Discussion:** Which approach would you use in production analysis? Why?
```

**Modules Where This Adds Value:**
- Module 2: Different thresholding approaches (percentile vs. standard deviation vs. IQR)
- Module 3: Anomaly detection methods (isolation forest vs. DBSCAN vs. statistical)
- Module 4: Clustering algorithms (k-means vs. hierarchical vs. HDBSCAN)
- Module 6: Timeline visualization (matplotlib vs. seaborn vs. plotly)

---

### 4. Security-to-Code Translation Exercises (Bridges Domain Gap)

**Concept:** Translate behavioral security indicators into detection code with Claude's help.

**Perfect For:**
- Security analysts learning to code
- Engineers learning security domain
- Teaching the analyst thought process

**Example Exercise:**

```markdown
### 📝 Module 4 Exercise: Behavioral Indicator Translation

**Behavioral Indicator (Plain English):**
"Detect when an employee accesses sensitive files outside their normal working hours, especially if they've recently received negative performance feedback."

**Part 1: Decomposition with Claude**
Ask Claude Code: "I need to implement the detection described above. Break down:
1. What data sources do I need?
2. What fields must each dataset contain?
3. What logic/calculations are required?
4. What edge cases should I consider?"

**Part 2: Implementation**
Write the Python code to implement the detection.

**Part 3: Reverse Translation**
Use Claude to generate an analyst-readable incident report template that explains:
- What this detection looks for
- Why it's a concerning behavior
- What follow-up investigation steps are needed

**Deliverable:** Both the code AND the analyst documentation.
```

**Additional Translation Exercises:**
- Module 2: "Abnormal USB device usage patterns" → detection code
- Module 3: "Lateral movement indicators" → pandas queries
- Module 5: "Pre-attack reconnaissance behavior" → feature engineering
- Module 6: "Staged exfiltration detection" → timeline analysis

---

### 5. Interactive Investigation Coaching (Analyst Workflow Training)

**Concept:** Flip from "here's how to analyze" to "figure it out with Claude as your analyst mentor."

**Implementation:**

```markdown
### 🔎 Module 3: Guided Investigation Exercise

You've been given `suspicious_logon.csv` containing 10,000 logon events from last month. Your task: identify potential insider threat activity.

**Instead of step-by-step instructions, work through this investigation with Claude Code:**

**Phase 1: Understanding**
1. Examine the data structure
2. Ask Claude: "I have logon data with these columns: [list]. What should I look for to identify insider threat indicators?"

**Phase 2: Exploration**
3. Ask Claude to suggest initial exploratory analyses
4. Implement 2-3 of the suggestions
5. Document findings

**Phase 3: Anomaly Identification**
6. Describe what you found to Claude
7. Ask: "Based on these patterns, what anomaly detection approach would you recommend?"
8. Implement the recommended approach

**Phase 4: Investigation**
9. Identify the top 3 anomalous users
10. Use Claude to help you build behavioral profiles
11. Ask: "What additional data would strengthen this investigation?"

**Deliverable:** Investigation report with findings, methodology, and recommendations.
```

**Why This Works:**
- Teaches investigation thinking, not just coding
- Models real-world analyst workflows
- Develops critical thinking about AI suggestions
- Prepares students for unstructured problems

---

### 6. Human Factors Taxonomy Navigator (Leverage Unique Content)

**Concept:** Use Claude Code to explore relationships in the complex HF_Taxonomy (observables.json, stages.json).

**Implementation:**

```markdown
### 🧠 Module 4 Exercise: Observable Mapping with Claude

The `HF_Taxonomy/` directory contains:
- `observables.json`: 100+ behavioral indicators
- `stages.json`: 5-stage insider threat model
- `consolidate_observables.py`: Utility script

**Task:** Map behavioral indicators to digital observables and threat stages.

**Step 1: Taxonomy Exploration**
Use Claude Code to analyze the taxonomy files:
```
I have a JSON file (HF_Taxonomy/observables.json) containing behavioral indicators.
Each has: id, text, sources, digitally_detectable, tags, related_to.

Help me understand:
1. How many observables map to "stage-2" behavior?
2. Which observables are digitally detectable via "logon" logs?
3. What are the relationships between observables?
```

**Step 2: Scenario Mapping**
Given this insider profile (Profiles/01_Dr_Julian_Reyes.json):
- Ask Claude to identify which observables from the taxonomy apply
- Determine what stage the insider is currently in
- Identify gaps in detection coverage

**Step 3: Detection Strategy**
Use Claude to help design a monitoring strategy:
- Which data sources are essential?
- What thresholds should trigger alerts?
- How do observables evolve across stages?
```

**Learning Outcomes:**
- Navigate complex JSON structures
- Understand behavioral progression
- Map theory to practice
- Identify detection gaps

---

### 7. Prompt Engineering Mini-Module (Meta-Skill)

**Concept:** Teach effective AI prompting as a core analyst skill (15-minute module).

**Module Structure:**

```markdown
### 💬 Module 1.5: Effective Prompting for Security Analysis

**Learning Objective:** Craft prompts that get useful, actionable results from AI assistants.

#### Bad vs. Good Prompts

**Scenario:** Your pandas merge is producing duplicate rows.

❌ **Bad Prompt:**
```
Fix my code
```

**Why it's bad:** No context, no data structure info, no description of expected behavior.

✅ **Good Prompt:**
```
I'm merging logon events (df_logon) with device events (df_device) by user_id and timestamp.

Expected: Each logon matched with device events within ±5 minutes
Actual: Getting duplicate rows for users with multiple devices

Here's my code:
[paste code]

Help me understand why duplicates appear and suggest fixes.
```

**Why it's good:** Context, expected vs. actual, specific problem, code included.

#### Practice Exercise

**Your Task:** Write good prompts for these situations:

1. You have a regex that works for 90% of log entries but fails on some
2. Your matplotlib plot has overlapping labels
3. You need to choose between k-means and DBSCAN for clustering
4. Your anomaly detection has too many false positives

**Test:** Try your prompts with Claude Code and refine based on results.

#### Prompt Templates for Common Tasks

**Debugging:**
```
I'm trying to [goal]. I expected [X] but I'm getting [Y].
Here's my code: [code]
Help me understand the root cause and suggest fixes.
```

**Explanation:**
```
Explain this code like I'm a [security analyst / developer]:
[code]
Focus on: [specific aspects you want explained]
```

**Alternative Approaches:**
```
I solved [problem] with [approach].
Show me 2 alternatives and explain when each is better.
```

**Security Analysis:**
```
I have [data type] with [columns].
I'm looking for [threat indicator].
What analysis approach would you recommend and why?
```
```

---

### 8. Claude Challenges (Optional Advanced Content)

**Concept:** Sidebar challenges for fast learners that require Claude assistance.

**Implementation in Each Module:**

```markdown
### 🏆 Claude Challenge: Advanced Persistence Detection

**For students who finish early:**

The main exercise covered common persistence mechanisms. Now use Claude Code to:

1. Identify 3 persistence techniques NOT covered in the lesson
2. Determine which ones could be detected in `device.csv`
3. Write detection logic for at least one
4. Document: What additional data sources would improve detection?

**Hint:** Ask Claude about registry-based, firmware-based, and network-based persistence.

**Bonus:** How would Scenario 4 (NAND Pinout Manipulation) evade standard persistence detection?
```

**Challenge Ideas by Module:**
- Module 2: Implement adaptive thresholding that learns normal behavior
- Module 3: Build a user behavior baseline using time-series analysis
- Module 4: Correlate psychometric indicators with digital observables
- Module 5: Engineer features that detect lateral movement
- Module 6: Reconstruct a timeline from incomplete/conflicting logs
- Module 7: Implement model drift detection

---

### 9. Code Review Lab (Quality + Learning)

**Concept:** After completing exercises, use Claude for security-focused code review.

**Implementation:**

```markdown
### 📋 Module 5: Code Review with Claude

**You've completed the detection model. Now review it for quality and security.**

**Step 1: Self-Review**
Review your own code for:
- Edge cases
- Performance with large datasets
- False positive/negative potential
- Code clarity

**Step 2: Claude Code Review**
Submit your code to Claude with this prompt:
```
Review this insider threat detection code for:
1. Security blind spots (what attacks could evade this?)
2. Data quality issues (what if logs are incomplete?)
3. Performance problems (will this scale to millions of events?)
4. Code quality (clarity, maintainability)

[paste your code]
```

**Step 3: Critical Evaluation**
- Which suggestions make sense for your use case?
- Which suggestions might introduce new problems?
- How would you prioritize the improvements?

**Step 4: Implement**
Make 2-3 high-priority improvements.

**Discussion:** How can you use AI code review in production environments? What are the risks?
```

---

### 10. Scenario Debrief Assistant (Retention + Application)

**Concept:** Use Claude to synthesize learning at the end of modules/scenarios.

**Implementation:**

```markdown
### 📝 End of Day 1: Scenario Debrief

**Part 1: Learning Synthesis**
Use Claude Code to help you write a 3-bullet summary of key learnings:

Prompt:
```
I just completed Day 1 of insider threat training covering:
- Aberrant behaviors and monitoring
- Logon session anomaly detection
- Psychometric clustering and observable mapping

Help me synthesize the 3 most important takeaways that I should remember and apply.
```

**Part 2: Transfer Learning**
Ask Claude:
```
We analyzed logon and device data today. How would these same techniques apply to:
1. Cloud infrastructure logs (AWS CloudTrail, Azure Activity Logs)?
2. OT/ICS environments (Modbus, DNP3 logs)?
3. Insider threats in AI/ML model access?
```

**Part 3: Investigation Planning**
Scenario: A nuclear facility has detected unusual file access patterns.
- Use Claude to help you plan an investigation using today's techniques
- What data would you collect?
- What analysis would you run first?
- How would you prioritize findings?

**Deliverable:** Personal investigation playbook for insider threat scenarios.
```

---

## Practical Implementation Recommendations

### Minimal Integration (Low Effort, High Value)
**Time Investment:** 2-3 hours of prep
**Classroom Time:** Adds ~15 minutes per module

1. **Add "Using Claude Code" section in Module 01** alongside Copilot intro
2. **Include prompt templates** in existing exercise instructions
3. **Add "Explore with Claude" boxes** after 3-4 key exercises

**Example:**
```markdown
### ✏️ Exercise 3.2: Anomaly Detection

[existing exercise instructions]

📝 **Explore with Claude:** After completing the exercise, ask Claude Code to explain an alternative anomaly detection approach and when it would be better.
```

### Moderate Integration (Substantial Value)
**Time Investment:** 1-2 days of prep
**Classroom Time:** Adds ~30 minutes per day

4. **Create 2-3 debugging checkpoints** with intentionally buggy code (Module 2, 3, 6)
5. **Add alternative solutions exploration** after major exercises (Module 3, 4, 5)
6. **Include taxonomy navigation exercise** using Claude (Module 4)
7. **Add prompt engineering mini-module** (Module 1, ~15 minutes)

### Maximum Integration (Course Transformation)
**Time Investment:** 3-5 days of prep
**Classroom Time:** Redesigns ~30% of exercises

8. **Build structured investigation workflows** using Claude as coach (Module 3, 6)
9. **Create Claude Challenges** for each module (optional advanced content)
10. **Build scenario debrief templates** (end of each day)
11. **Add code review lab** (Module 5 or 7)

---

## Unique Advantages for This Course

Claude Code's capabilities particularly benefit this course:

### Multi-File Context Understanding
- Navigate complex scenarios across profiles, observables, logs
- Example: "Compare Dr. Julian Reyes's profile with observables.json to identify detection gaps"

### Security Domain Knowledge
- Explain behavioral indicators in analyst-friendly language
- Bridge between security concepts and implementation
- Understand threat models and attack patterns

### Teaching Complex Concepts
- Break down insider threat stages
- Explain statistical methods (clustering, anomaly detection)
- Clarify data science techniques for non-programmers

### Investigation Coaching
- Guide through unstructured problems
- Suggest multiple analytical approaches
- Help prioritize findings

### Code Quality for Security
- Identify edge cases in detection logic
- Suggest handling for incomplete/malformed logs
- Performance optimization for large datasets

---

## Sample Integration Timeline

### Day 1 (4 hours)
- **Module 01:** Add Claude Code intro + Prompt Engineering (20 min)
- **Module 02:** Debugging checkpoint (10 min)
- **Module 03:** Investigation coaching exercise (20 min)
- **Module 04:** Taxonomy navigation with Claude (15 min)
- **End of Day:** Scenario debrief (10 min)

**Total Claude-focused time:** ~75 minutes (~31% of day)

### Day 2 (8 hours split into 2 sessions)
- **Module 05:** Alternative solutions lab (10 min)
- **Module 05:** Code review exercise (15 min)
- **Module 06:** Investigation workflow (25 min)
- **Module 07:** Security-to-code translation (20 min)
- **End of Day:** Scenario debrief (10 min)

**Total Claude-focused time:** ~80 minutes (~17% of day)

### Day 3 (4 hours)
- **Remaining modules:** Claude Challenges for early finishers
- **Synthesis:** Using Claude for capstone planning (if time allows)

---

## Assessment Integration

### Skills to Assess
1. **Prompt Engineering:** Quality of questions asked to Claude
2. **Critical Evaluation:** Ability to assess AI suggestions
3. **Tool Selection:** Choosing appropriate AI tool for task
4. **Investigation Thinking:** Using AI to enhance analysis, not replace thinking

### Assessment Methods

**Prompt Quality Rubric:**
- ❌ Vague: "Fix this"
- ⚠️ Basic: "This code doesn't work"
- ✅ Good: "This merge produces duplicates because..."
- ⭐ Excellent: "This merge produces duplicates. Expected behavior: X. Actual: Y. Code: [...]"

**Deliverable Examples:**
- Investigation report showing Claude conversations
- Documentation of alternative approaches explored
- Code review findings and responses
- Debrief synthesis with application examples

---

## Student Guidance Document

Provide students with a quick reference:

```markdown
## When to Use Which AI Assistant

### Use GitHub Copilot for:
- ✓ Fast code completion while typing
- ✓ Writing common patterns (loops, pandas operations)
- ✓ Boilerplate code
- ✓ Quick function implementations

### Use Claude Code for:
- ✓ Understanding complex code
- ✓ Debugging weird errors
- ✓ Exploring alternative approaches
- ✓ Connecting security concepts to code
- ✓ Analyzing multi-file relationships
- ✓ Investigation planning
- ✓ Code review and quality improvement

### Effective Prompting Tips:
1. **Context first:** Explain what you're trying to do
2. **Be specific:** Include expected vs. actual behavior
3. **Show your work:** Paste relevant code/data
4. **Ask for explanations:** Don't just accept solutions
5. **Request alternatives:** "Show me 2 other ways to do this"
6. **Iterate:** Refine your prompt based on responses

### Red Flags (Think Critically):
- ⚠️ AI suggests approaches that don't match your data structure
- ⚠️ Solutions work but you don't understand why
- ⚠️ Recommendations ignore security implications
- ⚠️ Code seems overly complex for the task

**Remember:** AI assistants are tools to enhance your analysis, not replace your thinking.
```

---

## Instructor Notes

### Common Student Challenges
1. **Over-reliance:** Students accept AI suggestions without understanding
   - **Mitigation:** Require explanations in deliverables
2. **Under-utilization:** Students struggle but don't ask AI for help
   - **Mitigation:** Structured checkpoints that require Claude use
3. **Poor prompting:** Vague questions get vague answers
   - **Mitigation:** Prompt engineering module + templates
4. **Tool confusion:** Not clear when to use which AI
   - **Mitigation:** Explicit guidance and dual-tool exercises

### Discussion Prompts
- "When did Claude give you a suggestion that didn't make sense? How did you figure that out?"
- "What prompt changes got you better results?"
- "How would you use these AI tools in your actual work environment?"
- "What are the risks of using AI for security analysis?"

### Time Management
- If running behind, make Claude Challenges optional
- Alternative solutions labs can be homework
- Scenario debriefs can be quick (5 min) vs. deep (15 min)

---

## Future Enhancements

### Potential Additions for Future Iterations:
1. **Claude Code Slash Commands:** Custom commands for common course tasks
2. **Pre-built Prompts Library:** Importable prompt templates
3. **Integration Scripts:** Helper functions for Claude interactions
4. **Capstone Claude Component:** Use Claude for open-ended investigation
5. **Assessment Automation:** Claude-assisted grading of investigation reports

### Feedback Collection
- Student surveys on AI tool usefulness
- Comparison of learning outcomes with/without Claude integration
- Time-to-completion for exercises
- Quality of investigation reports

---

## Appendix: Example Prompts

### For Students

**Debugging:**
```
I'm trying to merge logon and device logs by user_id and timestamp (±5 min window).

Expected: Each logon matched with concurrent device events
Actual: Getting 3x more rows than expected

Code:
df_merged = df_logon.merge(df_device, on='user_id', how='left')

Help me understand why I'm getting duplicates and how to fix it.
```

**Understanding:**
```
Explain this k-means clustering code like I'm a security analyst, not a data scientist:

[code here]

Focus on:
1. What does it actually do to the data?
2. Why would this help detect insider threats?
3. What are the limitations?
```

**Investigation:**
```
I have 50,000 logon events (columns: timestamp, user_id, src_ip, action, success).

I need to identify:
- Users logging in at unusual times
- Failed authentication spikes
- Lateral movement patterns

What analysis approach would you recommend and why?
Break it down into steps.
```

**Alternatives:**
```
I implemented anomaly detection using Isolation Forest:

[code here]

Show me:
1. An alternative using DBSCAN
2. Pros/cons of each approach
3. Which is better for insider threat detection and why
```

### For Instructors

**Content Development:**
```
I'm teaching insider threat detection to security analysts with mixed programming skills.

I have a module on behavioral timeline reconstruction from logs.

Suggest 3 debugging exercises where students must:
1. Identify the bug in provided code
2. Understand the root cause
3. Fix it and explain prevention

The bugs should be realistic errors analysts might make.
```

**Assessment Design:**
```
Design a rubric for evaluating student prompts to AI assistants.

Criteria:
- Context provided
- Specificity of question
- Code/data included
- Request for explanation vs. just solution

4 levels: Excellent, Good, Basic, Needs Improvement
```

---

## Version History

- **v1.0 (2025-10-17):** Initial integration guide created
  - 10 core integration strategies
  - Implementation recommendations (minimal/moderate/maximum)
  - Sample exercises and prompts
  - Student guidance and instructor notes

---

## Contact & Feedback

For questions or suggestions about Claude Code integration:
- Discuss during instructor prep sessions
- Test approaches with pilot groups
- Iterate based on student feedback
- Share successful modifications with teaching team
