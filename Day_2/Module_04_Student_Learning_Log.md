# Module 04 Student Learning Log
## Applying Human Reliability Programs

**Student Perspective:** Simulated student walkthrough
**Date:** 2025-10-17

---

## 🎯 Initial Impressions

**First Look at Module Title:**
"Applying Human Reliability Programs" - This sounds more formal/corporate than the previous modules. I'm expecting to see how psychology connects to the technical stuff we've been learning.

**Topics List Review:**
Wow, this is a BIG module - 11 major topics! That's way more than Modules 02 or 03. I'm estimately this will take 2-3 hours. The progression looks logical: theory → data loading → analysis → reporting.

---

## 📖 Section-by-Section Experience

### Section 1: Introduction to HRPs

**🕐 Time Started:** 0:00
**💭 Initial Thoughts:**

Reading the five-stage model:
1. Opportunity & Security Vulnerability
2. Psychological Vulnerability
3. Motivation
4. Catalyst Event
5. Malicious Action

**✅ What Clicked:**
- This maps perfectly to the scenarios we saw in Module 01 (Dr. Julian Reyes, Marcus Bennett, etc.)!
- I can see how this is a progression - not just "good person" → "bad person" overnight
- The catalyst event concept is interesting - explains why timing matters

**❓ Questions That Arose:**
- How do we know which stage someone is in from just log data?
- Can someone skip stages? Or go backwards?
- Is this model validated by research or theoretical?

**🎓 Learning Note:**
This feels very academic/theoretical. I appreciate the framework but wondering how it translates to actual detection.

**⏱ Time Spent:** ~10 minutes reading

---

### Section 2: Load Datasets

**🕐 Time Started:** 0:10

**💭 Thoughts:**
Finally, code! Let's load the data.

```python
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from datetime import datetime

logon_df = pd.read_csv('Module_4/logon.csv')
device_df = pd.read_csv('Module_4/device.csv', parse_dates=['date'])
http_df = pd.read_csv('Module_4/http.csv', parse_dates=['date'])
psychometric_df = pd.read_csv('Module_4/psychometric.csv')
```

**✅ What Worked Well:**
- Clear imports
- Straightforward loading
- parse_dates hint is helpful

**❓ Questions:**
- Wait, where did `psychometric.csv` come from? This is new!
- How was this psychometric data collected in a real scenario?
- Should I check the data sizes before proceeding?

**🤔 Confusion Point #1:**
The comment says "# ldap_df = pd.read_csv('Module_1/LDAP/2009-12.csv')" - is this optional? Should I uncomment it? Not clear.

**Student Action:**
I'd probably run a quick `len(http_df)` to see data size. *[Runs code]* Whoa, 7.3 million rows! This is way bigger than Module 03's 850K logon events.

**⏱ Time Spent:** ~5 minutes

---

### Section 3: Psychometric Profiling

**🕐 Time Started:** 0:15

**💭 First Impressions:**
This is fascinating but also... ethically complex? The module acknowledges it's "latent" in real scenarios. Good to know this is primarily educational.

**Reading the Big Five Explanation:**

| Trait | My Understanding |
|-------|------------------|
| Openness (O) | Creativity, new ideas - makes sense |
| Conscientiousness (C) | Organization, rule-following - AH! Low C = insider risk |
| Extraversion (E) | Social behavior - not sure how this connects to insider threats? |
| Agreeableness (A) | Kindness, trust - wait, HIGH agreeableness is risky? That's counter-intuitive! |
| Neuroticism (N) | Emotional instability - yeah, this makes sense for risk |

**❓ Confusion Point #2:**
Why is HIGH Agreeableness a risk factor? The explanation says "susceptibility to manipulation or difficulty asserting boundaries" - but that's not what I normally think of as "agreeable." I'd need to process this.

**Looking at the Code:**

```python
LOW_CONSCIENTIOUSNESS_THRESHOLD = 25
HIGH_NEUROTICISM_THRESHOLD = 40
HIGH_AGREEABLENESS_THRESHOLD = 40
```

**❓ Question:**
Where do these thresholds come from? Are they validated? Or instructor-chosen for pedagogy?

**Running the analysis:**
```python
psychometric_df['low_conscientiousness'] = psychometric_df['C'] < LOW_CONSCIENTIOUSNESS_THRESHOLD
psychometric_df['psychological_risk'] = psychometric_df['low_conscientiousness'] | psychometric_df['high_agreeableness']
```

**🎓 Learning Moment:**
Using the `|` (OR) operator to combine risks is clever. So we're saying "flag if EITHER condition is true."

**Viewing Results:**
451 users out of 1,000 are flagged (45.1%). That seems... high? Is that realistic?

**🤷 Thought:**
I wonder if in a real organization, 45% of people would actually be flagged as "psychological risk." That would create a LOT of false positives.

**The Visualization:**
The histograms are helpful! I can see the distribution clearly. But...

**❓ Confusion Point #3:**
The vertical red line shows the threshold, but I don't have an intuitive sense of whether C=25 is reasonable. Is that 1 standard deviation below mean? Median? Would be helpful to see statistical context.

**⏱ Time Spent:** ~25 minutes (lots of thinking about ethics and thresholds)

---

### Section 4: HTTP Activity Analysis

**🕐 Time Started:** 0:40

**📝 Reading the Introduction:**
"Insider threat investigations often rely on recognizing patterns of behavior that individually seem harmless but, when connected, suggest preparation for malicious activity."

**✅ This Resonates:**
Yes! This is exactly what we learned in Module 03 with the behavioral timelines.

**The Behavior Dimensions Table:**

| Behavior Type | My Interpretation |
|---------------|-------------------|
| Research Activity | Learning how to attack |
| Tool Access | Getting the weapons |
| External Hosting/Sharing | Setting up exfiltration infrastructure |
| Behavioral Cover | Hiding in plain sight |

**💡 Insight:**
This is teaching me to think like a threat hunter - not just "suspicious URL" but "suspicious SEQUENCE."

**Running the Code:**

Step 1 - Viewing the data:
```python
http_df.head()
```

**Observation:**
URLs are real domains (espn.com, aol.com, wordpress.com). This makes it feel realistic.

**Step 2 - Time-based enrichment:**
```python
http_df['hour'] = http_df['date'].dt.hour
http_df['day_of_week'] = http_df['date'].dt.day_name()
http_df['domain'] = http_df['url'].str.extract(r'https?://([^/]+)')
```

**✅ What I Learned:**
The regex `r'https?://([^/]+)'` extracts just the domain. I should remember this pattern!

**Step 3 - Suspicious Keywords:**
```python
suspicious_keywords = [
    'secure', 'leak', 'encrypt', 'anonymous', 'hide', 'darkweb', 'questions',
    'steg', 'upload', 'cloud', 'fileshare', 'exfil', 'giga', 'mega', 'stackexchange'
]
```

**❓ Questions:**
- Why is 'questions' suspicious? (Oh wait - stackexchange questions about hiding files!)
- Why is 'secure' suspicious? Wouldn't that be normal for secureserver.net?
- 'giga' and 'mega' - I get it (mega.nz, gigafile), but wouldn't this flag legitimate cloud storage?

**🤔 Concern:**
This feels like it would generate a LOT of false positives. What about normal business use of cloud storage?

**Step 4 - Base64 Detection:**

**🚨 Confusion Point #4 (Major):**
The `is_base64()` function is complex. Let me trace through it:

```python
def is_base64(encoded_string):
    try:
        missing_padding = len(encoded_string) % 4
        if missing_padding:
            encoded_string += '=' * (4 - missing_padding)
        decoded_text = base64.b64decode(encoded_string, validate=True)
        decoded_text.decode('utf-8')
        if len(decoded_text) == 0:
            return False
        return True
    except (base64.binascii.Error, UnicodeDecodeError):
        return False
```

**What I Understand:**
- Base64 needs padding to multiples of 4
- Try to decode, if it works it might be base64
- If it decodes to empty string, it's not meaningful base64

**What I DON'T Understand:**
- Why are we looking for base64 in URLs? Is this a steganography thing?
- How does this connect to the insider threat stages?
- Would a student without security background get this?

**💡 Realization (after reading ahead):**
OH! Looking at Step 6, there's an example: `'Next Drop: 03/06/2010 00:47 AM'` - this is encoded coordination between insider and handler! That's brilliant.

**📚 Pedagogical Note:**
It might help to show the example BEFORE introducing the detection code. Motivation → Implementation makes more sense than Implementation → Motivation.

**Step 7 - Sessionization:**
```python
http_df['time_since_last_event'] = http_df.groupby('user')['date'].diff().dt.total_seconds() / 60
http_df['new_session'] = (http_df['time_since_last_event'] > 30) | (http_df['time_since_last_event'].isnull())
http_df['session_id'] = http_df.groupby('user')['new_session'].cumsum()
```

**🎓 Cool Technique Learned:**
Using `.cumsum()` on boolean values to create session IDs! I've seen this in Module 03 but didn't fully grasp it. Now it clicks.

**Step 8 - User Suspicious Counts:**
Results show CPW0003 has 691 suspicious visits. That person is VERY suspicious!

**❓ Question:**
Should we look at that user specifically? The module doesn't guide us to investigate them further. Would be cool to drill down.

**⏱ Time Spent:** ~35 minutes (lots of thinking about the base64 detection)

---

### Section 5: Device and Logon Event Analysis

**🕐 Time Started:** 1:15

**📝 Reading the Introduction:**
This section ties together logon times + device insertion/removal + HTTP activity. This is where it gets interesting!

**The Behavior Monitoring Table:**

| Behavior | My Concern Level |
|----------|------------------|
| Unusual Logon Hours | Medium - could be legitimate shift work |
| Long Open Sessions | Low - unless combined with other factors |
| Rapid Device Insertions/Removals | HIGH - this seems very suspicious |
| Device Use Without Normal Work Activity | HIGH - why insert a USB if not working? |

**Device Analysis Code:**

Step 2 - Daily Usage:
```python
device_df['day'] = device_df['date'].dt.date
daily_device_usage = device_df.groupby(['user', 'day']).size().reset_index(name='device_events')
```

**✅ Technique Learned:**
The pattern of: groupby → size() → reset_index(name='...') is appearing repeatedly. This is clearly an important data wrangling pattern I should master.

**Step 3 - Deviation Detection:**
```python
daily_device_usage['significant_deviation'] = daily_device_usage['device_events'] > (1.5 * daily_device_usage['avg_device_events'])
```

**❓ Question:**
Why 1.5x? Why not 2x or 3x? Is this threshold tunable?

**The Visualization:**
The bar chart shows top deviations. Helpful! But...

**🤔 Observation:**
Some users have deviations of 50+ events from their average. That's HUGE. What's causing that? Forensic investigation? Batch data transfer? Malware?

**Step 4 - Fast Cycles:**
```python
device_df['fast_cycle'] = (
    (device_df['activity'] == 'Insert') &
    (device_df['next_activity'] == 'Remove') &
    (device_df['time_diff_minutes'] <= 1)
)
```

**💡 Insight:**
Insert → Remove in under 1 minute is suspicious. Either:
1. Quick data grab
2. Testing if device works
3. Accidental insertion

**Results Show:**
MRM0638 has 161 fast cycles! That's either very suspicious or very clumsy.

**The Visualization #2:**
Top 20 users by fast cycles. This is actionable intelligence!

**Step 5 - Psychometric Filter:**

**🤯 WHOA! Plot Twist:**
```python
critical_risk_users = merged_df[(merged_df['C'] < LOW_CONSCIENTIOUSNESS_THRESHOLD) &
                                (merged_df['N'] > HIGH_NEUROTICISM_THRESHOLD)]
```

Results: Empty DataFrame!

**What This Means:**
None of the fast-cycle users match the STRICT psychological profile (low C AND high N).

**Student Reaction:**
This is... anticlimactic? Or is it teaching us that correlation isn't perfect? Maybe the comment about using `psychometric_df_high_risk` instead would give better results?

**❓ Confusion Point #5:**
The code shows two different approaches (strict AND vs. looser OR) but doesn't explain WHICH to use or WHY. I'd be uncertain which approach to take forward.

**⏱ Time Spent:** ~30 minutes

---

### Section 6: Cross-Analysis and Risk Scoring

**🕐 Time Started:** 1:45

**💭 Thoughts:**
Finally! We're combining everything. This is where it should all come together.

**The Risk Scoring Formula:**
```python
merged_risk_data['psychological_risk_score'] = (
    merged_risk_data['low_conscientiousness'].astype(int) * 2 +
    merged_risk_data['high_neuroticism'].astype(int) * 2 +
    merged_risk_data['high_agreeableness'].astype(int) * 1
)
```

**✅ What Makes Sense:**
- Low C and High N both weighted at 2 (more important)
- High A weighted at 1 (less important)
- This creates a 0-5 scale

**❓ Questions:**
- Who decided these weights? Research? Instructor choice?
- Why not include Openness or Extraversion?

**Behavioral Risk Score:**
```python
merged_risk_data['behavioral_risk_score'] = merged_risk_data['total_fast_cycles'] / merged_risk_data['total_fast_cycles'].max() * 5
```

**💡 Smart!**
Normalizing to 0-5 scale to match psychological risk. This makes them combinable.

**Results:**
Top user: CCF0894 (Colby Cadman French) - 6.91 cumulative risk

**🤔 Thought:**
We now have a prioritized list! This is exactly what an analyst needs. But should we investigate CCF0894 now? The module doesn't guide us to.

**⏱ Time Spent:** ~15 minutes

---

### Section 7: User Report Function

**🕐 Time Started:** 2:00

**💭 Reading the Explanation:**
This section explains the PURPOSE of the function before showing the code. I appreciate that!

**The Function:**
```python
def generate_user_report(user_id):
    # ... comprehensive reporting code ...
```

**✅ What I Like:**
- Shows psychometric profile
- Shows device activity
- Shows HTTP activity
- All in one place!

**Testing with ONS0995 (Otto Nero Schwartz):**

Results:
- C: 21 (LOW - flagged!)
- A: 41 (HIGH - flagged!)
- Psychological Risk: True
- No fast cycles
- 9 suspicious HTTP requests out of 74 total

**💡 Insight:**
This user is psychologically risky but behaviorally moderate. Interesting profile!

**❓ Question I'd Ask:**
Can we see WHICH URLs were suspicious for ONS0995? The function doesn't show that detail.

**💻 What I'd Try:**
```python
http_df[(http_df['user'] == 'ONS0995') & (http_df['suspicious_flag'] == True)][['date', 'url']]
```

**⏱ Time Spent:** ~10 minutes

---

### Section 8: Session Timeline Analysis (The Big One)

**🕐 Time Started:** 2:10

**💭 Initial Reaction:**
This code block is LONG (100+ lines). This is the most complex code in the module.

**🚨 Cognitive Load Warning:**
I'm starting to feel overwhelmed. Let me break this down step by step.

**Hypothesis Statement:**
"a user may Logon, insert a device, perform HTTP activity, remove the device, and log off"

**✅ This is Clear:**
We're looking for the FULL ATTACK PATTERN, not just individual pieces.

**Step 1-5: Building Sessions:**

The logic:
```python
for user, group in logon_df.groupby('user'):
    current_logon_time = None
    for idx, row in group.iterrows():
        if activity == 'Logon':
            if current_logon_time is not None:
                # Close previous session
            current_logon_time = event_time
        elif activity == 'Logoff':
            if current_logon_time is not None:
                # Record complete session
```

**🤔 Confusion Point #6:**
This handles cases where someone logs in twice without logging off (closes at the new logon). But what about someone who NEVER logs off? That session just stays open?

**❓ Question:**
What's a "bad session" where `logon_time > logoff_time`? The code filters these out but doesn't explain how they occur.

**Results:**
464,466 sessions created. That's a LOT!

**Step 6-9: Merging with HTTP Suspicious:**

```python
for user, group in http_grouped:
    # ... match HTTP events to sessions ...
    if session_row['logon_time'] <= http_time <= session_row['logoff_time']:
        sessions.loc[session_row.name, 'suspicious_url'] = row['url']
```

**✅ Logic Makes Sense:**
For each suspicious HTTP request, find which session it occurred in.

**Results:**
Only 5 suspicious sessions! Out of 464K sessions, only 5 have base64-encoded URLs.

**💡 Realization:**
This is actually really selective. We're not flagging people for visiting "cloud.org" - we're flagging people for accessing URLs with encoded messages!

**Device Activity Addition:**

Looking at the final result:
```
User: ONS0995
logon_time: 2010-03-06 01:41:56
device_insert_activity: 2010-03-06 01:47:08
device_remove_activity: 2010-03-06 01:48:47
logoff_time: 2010-03-06 02:40:55
url: https://securemegauploads.com/TmV4dCBEcm9wOiAw...
```

**🎯 Holy Cow!**
This is a COMPLETE insider threat timeline:
1. User logs in at 1:41 AM (suspicious hour!)
2. Inserts device at 1:47 AM (6 minutes later)
3. Removes device at 1:48 AM (99 seconds later - fast cycle!)
4. Accesses base64-encoded URL during session
5. Logs off at 2:40 AM

**💡 This is the "smoking gun"!**

**⏱ Time Spent:** ~40 minutes (this was complex!)

---

### Sections 9 & 10: Challenge and Incident Report

**🕐 Time Started:** 2:50

**Section 9: Challenge - Psychometric Group Targeting:**

This is asking me to:
1. Select users based on psychometric traits
2. Justify the grouping
3. Identify relevant observables

**💭 Thoughts:**
This is good - it's making me THINK, not just run code. But it's also open-ended, which could be intimidating.

**What I'd Want:**
- Example of a completed challenge
- Guidance on format
- Is this graded? Peer-reviewed?

**Section 10: Incident Report:**

Template provided but... blank.

**❓ Questions:**
- Is this individual or group work?
- Are we supposed to investigate ONS0995 based on what we found?
- How long should this report be?
- What format? Markdown? PDF?

**🤔 Observation:**
These open-ended exercises are pedagogically valuable but might need more scaffolding for students. Maybe provide a "sample report" for a different user?

**⏱ Time Spent:** ~15 minutes thinking about approach

---

## 📊 Overall Module Experience Summary

### ⏱ Total Time Spent: ~3 hours 5 minutes

### 🎯 Learning Objectives - Did I Achieve Them?

| Objective | Achieved? | Notes |
|-----------|-----------|-------|
| Understand HRP framework | ✅ Yes | The 5-stage model is clear |
| Psychometric profiling | ⚠️ Partial | Understand mechanics, but threshold selection unclear |
| HTTP behavioral analysis | ✅ Yes | Base64 detection was brilliant! |
| Device activity analysis | ✅ Yes | Fast cycles concept is powerful |
| Cross-analysis/risk scoring | ✅ Yes | Loved seeing it all come together |
| Create incident reports | ❓ Unclear | Open-ended, would want more guidance |

### 💪 What I Learned (Concrete Skills)

1. **Big Five Personality Traits** and how they map to insider risk
2. **Base64 encoding/decoding** for covert communication
3. **Session reconstruction** from logon/logoff events
4. **Risk score calculation** by combining multiple indicators
5. **Timeline correlation** across multiple data sources
6. **Fast device cycle detection** as behavioral anomaly
7. **Pandas techniques**:
   - `.groupby().cumsum()` for session IDs
   - `.merge()` for cross-dataset analysis
   - `.shift()` for temporal comparisons

### 🌟 Module Highlights (What Worked REALLY Well)

1. **The ONS0995 Timeline:** Seeing the complete attack pattern was the "aha!" moment
2. **Progressive Complexity:** Each section built on the previous
3. **Real-World Feel:** The base64-encoded messages felt authentic
4. **Multiple Data Sources:** Learning to correlate psychometric + behavioral + technical
5. **Risk Scoring Framework:** Practical and actionable

### 😕 Challenges & Confusion Points

1. **Threshold Justification:**
   - Where do C<25, N>40, A>40 come from?
   - Would benefit from statistical context (mean, std dev, percentiles)

2. **Agreeableness Paradox:**
   - "High agreeableness = risky" is counter-intuitive
   - Needs more explanation of WHY this matters for insider threats

3. **Empty Results in Step 5:**
   - The strict psychological filter returns no users
   - Feels like hitting a dead end
   - Should there be instructor guidance here?

4. **Session Building Complexity:**
   - The nested loop logic is hard to follow
   - Would benefit from a diagram or step-by-step example

5. **Missing Guidance on Final Exercises:**
   - Challenge and Incident Report are very open-ended
   - Would appreciate rubric or example

### ❓ Questions I'd Ask the Instructor

1. **Conceptual:**
   - "How do organizations actually collect psychometric data without violating privacy?"
   - "Can someone be in multiple stages simultaneously?"
   - "What's the false positive rate in real deployments?"

2. **Technical:**
   - "Why is the base64 detection looking at URL paths specifically?"
   - "Should we investigate the top risk users (CCF0894, etc.) now or later?"
   - "What happens to sessions that never get a logoff event?"

3. **Practical:**
   - "How would I tune these thresholds for my own organization?"
   - "What's the recommended format for the incident report?"
   - "Should we write individual or team reports?"

### 💡 Suggestions for Improvement

1. **Add "Worked Example" for Each Section:**
   - Show a complete analysis of ONE user before asking students to do it

2. **Threshold Justification:**
   - Add cell showing distribution statistics
   - Explain where 25/40/40 thresholds come from
   - Maybe make it an interactive exercise to SET thresholds

3. **Early Motivation for Base64:**
   - Show the decoded message BEFORE the detection code
   - "Here's what insiders are doing → here's how we detect it"

4. **Session Building Visualization:**
   - Diagram showing logon/logoff pairing logic
   - Example with 2-3 events to trace through

5. **Guided Investigation:**
   - After identifying ONS0995's suspicious session, add:
     - "Now investigate this user's full timeline"
     - "What other anomalies do you see?"
     - Prompt students to dig deeper

6. **Scaffold the Open-Ended Exercises:**
   - Provide sample challenge response
   - Include incident report rubric
   - Show example of peer's work (anonymized)

7. **Add "Reflection Questions":**
   - "What surprised you most in this analysis?"
   - "Which risk factors do you think are most predictive?"
   - "How would you feel conducting this type of surveillance in your organization?"

### 🎓 Pedagogical Observations

**Strengths:**
- Authentic scenario (ONS0995 timeline)
- Progressive skill building
- Combines theory (5-stage model) with practice (coding)
- Realistic data volumes (7.3M HTTP records!)

**Areas for Enhancement:**
- More worked examples before independent work
- Clear learning checkpoints ("You should now be able to...")
- Rubrics for open-ended exercises
- Peer learning opportunities (discuss findings)

### 🚀 Post-Module Confidence

On a scale of 1-10, how confident am I to:

| Task | Confidence | Why |
|------|------------|-----|
| Explain the 5-stage model | 8/10 | Clear framework, would want more examples |
| Use psychometric data for risk assessment | 6/10 | Mechanics clear, ethical concerns remain |
| Detect base64-encoded communications | 9/10 | This was the clearest part! |
| Build session timelines from logs | 7/10 | Worked in this context, would want more practice |
| Calculate multi-factor risk scores | 8/10 | Formula clear, weight selection unclear |
| Write an insider threat report | 5/10 | Would want rubric and examples |

**Overall Module Confidence:** 7.5/10

---

## 📝 Student Action Items (If This Were Real)

- [ ] Review Big Five personality research to understand A/N/C/E/O better
- [ ] Practice base64 encoding/decoding manually
- [ ] Create my own incident report for ONS0995
- [ ] Investigate the other 4 suspicious sessions
- [ ] Research: How do real organizations handle psychometric screening?
- [ ] Re-run analysis with different thresholds to see sensitivity
- [ ] Build a Jupyter widget to interactively tune risk weights

---

## 🎯 Final Reflection

**What Made This Module Special:**
The moment I saw ONS0995's complete timeline - logon at 1:41 AM, device insert/remove, base64 URL, logoff at 2:40 AM - everything clicked. That's when I went from "learning techniques" to "conducting an investigation."

**What I'll Remember:**
Not just the code, but the THINKING. How to connect dots across datasets. How psychological traits inform behavioral expectations. How patterns that seem innocent individually become concerning in sequence.

**What I'd Tell Future Students:**
"Don't rush Section 8. The session timeline code is dense, but that's where the 'aha' moment happens. Trace through it slowly. Draw it out. It's worth it."

**Grade I'd Give This Module:**
A- (93%)

**Why not A+?**
The open-ended final exercises need more scaffolding, and some threshold choices need better justification. But the core content is exceptional.

---

**End of Student Learning Log**
