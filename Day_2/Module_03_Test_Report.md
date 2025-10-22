# Module 03 Testing Report
## Insider Threat Exploration

**Test Date:** 2025-10-17
**Status:** ✅ ALL TESTS PASSED

---

## Test Summary

All challenges in Module 03 have been tested and verified to execute correctly. This module focuses on temporal analysis of logon behavior to detect insider threat patterns.

### Challenges Tested

| Challenge | Status | Key Findings |
|-----------|--------|--------------|
| Initial Analysis: Top Users | ✅ Pass | 10 users identified, 47-53% after-hours activity |
| Challenge 1.1.1: Login Behavior Shifts | ✅ Pass | 4 anomalous users detected above mean activity |
| Challenge 1.1.2: Session Lengths | ✅ Pass | 5,508 long sessions (>12h) detected |
| Challenge 1.1.3: Weekly Heatmap | ✅ Pass | Heatmap generated for top 10 users across weekdays |
| Challenge 1.1.4: Suspicious Gaps | ✅ Pass | 29,744 outlier gaps detected (>3 std dev) |
| Challenge 1.1.5: Weekend Sessions | ✅ Pass | 318 Friday→Saturday sessions identified |

---

## Dataset Statistics

**Logon Data:**
- Total logon events: **849,579**
- Unique users: **1,000**
- Date range: **2010-01-04 to 2011-05-14** (416 days)
- Activity types: Logon, Logoff

**Device Data:**
- Total device events: **65,668**
- Same date range as logon data

---

## Detailed Test Results

### Initial Analysis: Top 10 Users by Logon Count

**Methodology:**
- Count total logons per user
- Calculate after-hours activity (before 8am or after 6pm)
- Sort by total logons and select top 10

**Results:**

| User | Total Logons | After-Hours % |
|------|--------------|---------------|
| DTAA/CGM0994 | 5,110 | 52.2% |
| DTAA/IRC0991 | 5,015 | 51.1% |
| DTAA/DSM0990 | 4,986 | 53.0% |
| DTAA/JCC0998 | 4,980 | 53.7% |
| DTAA/KEE0997 | 4,942 | 47.8% |

**Key Observation:**
Top users all have ~50% after-hours activity, suggesting potential shift work or global team collaboration.

---

### Challenge 1.1.1: Analyzing and Visualizing Login Behavior Shifts

**Objective:** Identify statistically anomalous login patterns.

**Steps Implemented:**
1. ✅ Created `avg_logins_per_day` column (total_logons / unique_days)
2. ✅ Calculated mean (11.89) and std dev (0.19)
3. ✅ Flagged users with avg > mean
4. ✅ Created color-coded visualization

**Results:**
- **4 anomalous users** detected above mean
- Threshold: 11.89 logins/day
- Top user: 12.28 logins/day

**Anomalous Users:**
```
DTAA/CGM0994: 12.28 logins/day
DTAA/IRC0991: 12.06 logins/day
DTAA/DSM0990: 11.99 logins/day
DTAA/JCC0998: 11.97 logins/day
```

**Visualization:** Red bars for anomalous users, blue for normal

---

### Challenge 1.1.2: Estimate Session Lengths

**Objective:** Calculate session duration from Logon→Logoff pairs.

**Methodology:**
- Sort events by user and timestamp
- Identify consecutive Logon→Logoff pairs for same user
- Calculate duration in hours
- Flag sessions >12 hours

**Results:**
- **Valid sessions detected:** 362,327
- **Long sessions (>12h):** 5,508 (1.5% of all sessions)
- **Longest session:** 12.89 hours
- **Most common long-session user:** DTAA/AEG0905 (dozens of 12+ hour sessions)

**Suspicious Pattern Identified:**
User DTAA/AEG0905 shows consistent 12-hour sessions, suggesting:
- Legitimate shift work pattern, OR
- Automated session maintenance, OR
- Session timeout evasion technique

**Recommendation:** Cross-reference with activity logs to determine if sessions were active.

---

### Challenge 1.1.3: Weekly Logon Heatmap

**Objective:** Visualize logon patterns across days of the week.

**Methodology:**
- Extract weekday from timestamps
- Count logons per user per weekday
- Generate heatmap for top 10 users

**Results:**

**Heatmap Dimensions:** 10 users × 6 weekdays (no Sunday data)

**Sample Weekday Distribution:**

| User | Mon | Tue | Wed | Thu | Fri | Sat |
|------|-----|-----|-----|-----|-----|-----|
| DTAA/CGM0994 | 981 | 1,060 | 1,034 | 1,022 | 1,006 | 7 |
| DTAA/BJM0992 | 937 | 1,000 | 1,049 | 1,008 | 902 | 10 |

**Key Observations:**
- **Saturday activity is minimal** (7-11 logons vs. 900-1,060 on weekdays)
- **No Sunday data** in the dataset
- **Weekday distribution is relatively uniform** (900-1,100 logons/day)
- Suggests standard M-F work schedule for most users

---

### Challenge 1.1.4: Detect Suspicious Logon Gaps

**Objective:** Identify unusual time gaps between consecutive logons.

**Methodology:**
- Calculate time gap between consecutive logons per user
- Compute mean and standard deviation of gaps per user
- Flag gaps >3 standard deviations from user's mean

**Results:**
- **Total outlier gaps:** 29,744 (3.5% of all logon events)
- **Users with outlier gaps:** 999 (99.9% of all users)
- **Most common outlier pattern:** ~65-hour gaps (weekend + workday)

**Example Outlier (DTAA/AAA0371):**
```
User avg gap: 11.87 hours
User std dev: 16.95 hours
Threshold (mean + 3*std): 62.72 hours

Detected gaps: 64-65 hours (every Monday morning)
Pattern: Friday evening → Monday morning
```

**Key Insight:**
Most "outliers" are legitimate weekend gaps. This highlights the importance of:
- Context-aware thresholds
- Separating weekday vs. weekend patterns
- Combining multiple indicators

**Potential Improvement:**
Filter out weekends before calculating gaps, or use separate thresholds for weekday vs. weekend gaps.

---

### Challenge 1.1.5: Long Weekend Sessions

**Objective:** Identify users logging in Friday and not logging off until Saturday.

**Methodology:**
- Filter for Friday logons
- Check if next event is Logoff on Saturday
- Flag users with repeated weekend work patterns

**Results:**
- **Friday logons:** 90,036
- **Friday→Saturday sessions:** 318 (0.35% of Friday logons)
- **Users with weekend sessions:** 98 (9.8% of all users)

**Top Repeat Weekend Workers:**

| User | Weekend Sessions |
|------|------------------|
| DTAA/CLB0995 | 11 |
| DTAA/ELD1000 | 9 |
| DTAA/BIR0534 | 8 |
| DTAA/NHH0566 | 8 |
| DTAA/OYR0801 | 7 |

**Risk Assessment:**
- **User DTAA/CLB0995:** 11 weekend sessions over 416 days suggests:
  - Dedicated/committed employee, OR
  - On-call rotation, OR
  - Potential data exfiltration during off-hours

**Recommendation:** Investigate what activities occurred during these weekend sessions.

---

## Code Quality Assessment

### Strengths

1. **Progressive Complexity:**
   - Starts simple (count logons)
   - Builds to complex (statistical outlier detection)
   - Good pedagogical flow

2. **Real-World Relevance:**
   - All challenges map to actual insider threat indicators
   - Techniques are directly applicable to SOC analysis

3. **Visualization Integration:**
   - Matplotlib and Seaborn used effectively
   - Visual outputs aid pattern recognition

4. **Data Manipulation Skills:**
   - `shift()` for temporal comparisons
   - `groupby()` aggregations
   - datetime operations
   - Statistical calculations (mean, std dev)

### Observations

1. **All Challenges Fully Implemented:**
   Unlike Module 02 (which had empty exercise cells), all Module 03 challenges include complete working code.

2. **No Missing Dependencies:**
   All required libraries (pandas, matplotlib, seaborn) are available in the virtual environment.

3. **Large Dataset Performance:**
   - 850K rows process quickly (<30 seconds for all tests)
   - Code is reasonably efficient
   - No obvious performance bottlenecks

### Potential Improvements

1. **Challenge 1.1.4 (Suspicious Gaps):**
   - Current implementation flags many legitimate weekend gaps
   - **Suggestion:** Add weekend-aware logic:
     ```python
     # Filter out Friday→Monday gaps before outlier detection
     logon_df['is_weekend_gap'] = (
         (logon_df['prev_time'].dt.dayofweek == 4) &  # Friday
         (logon_df['date'].dt.dayofweek == 0)  # Monday
     )
     logon_df_filtered = logon_df[~logon_df['is_weekend_gap']]
     ```

2. **Challenge 1.1.2 (Session Lengths):**
   - Assumes next Logoff belongs to previous Logon
   - **Edge Case:** What if user has concurrent sessions on different PCs?
   - **Suggestion:** Add PC matching:
     ```python
     valid_sessions = logon_pairs[
         (logon_pairs['activity'] == 'Logon') &
         (logon_pairs['next_event'] == 'Logoff') &
         (logon_pairs['user'] == logon_pairs['user'].shift(-1)) &
         (logon_pairs['pc'] == logon_pairs['pc'].shift(-1))  # Same PC
     ]
     ```

3. **Challenge 1.1.5 (Weekend Sessions):**
   - Currently only looks at immediate next event
   - Might miss cases where user has multiple activities before logoff
   - Works for this dataset but could be more robust

---

## Integration with Course Scenarios

This module's techniques directly support analysis of the four insider scenarios:

### Scenario 1: Dr. Julian Reyes (BLE Backdoor)
**Applicable Techniques:**
- Challenge 1.1.2: Long sessions during firmware development
- Challenge 1.1.5: Weekend sessions for covert testing

### Scenario 2: Marcus Bennett (V2V Manipulation)
**Applicable Techniques:**
- Challenge 1.1.1: Anomalous login frequency during attack preparation
- Challenge 1.1.4: Suspicious gaps indicating covert activities

### Scenario 3: Ryan McAllister (PIXHELL Exfiltration)
**Applicable Techniques:**
- Challenge 1.1.1: After-hours activity percentage
- Challenge 1.1.5: Weekend sessions for data staging

### Scenario 4: Chris Langley (NAND Implant)
**Applicable Techniques:**
- Challenge 1.1.3: Unusual weekday patterns during hardware access
- Challenge 1.1.2: Extended sessions for firmware modification

---

## Student Learning Outcomes

By completing this module, students will be able to:

✅ **Data Manipulation:**
- Load and parse CSV files with pandas
- Convert and manipulate datetime fields
- Use shift() for temporal comparisons
- Perform groupby aggregations

✅ **Statistical Analysis:**
- Calculate mean and standard deviation
- Identify outliers using statistical thresholds
- Apply anomaly detection to behavioral data

✅ **Temporal Analysis:**
- Extract time-based features (hour, weekday)
- Calculate session durations
- Detect unusual time gaps
- Identify after-hours activity

✅ **Visualization:**
- Create horizontal bar charts with matplotlib
- Build heatmaps with seaborn
- Overlay multiple data dimensions
- Use color to highlight anomalies

✅ **Insider Threat Detection:**
- Recognize behavioral indicators
- Identify suspicious patterns
- Prioritize users for investigation
- Combine multiple indicators

---

## Recommendations for Course Delivery

### Before Class

- [ ] Verify data files are accessible (Module_3/logon.csv, device.csv)
- [ ] Test notebook in JupyterLab environment
- [ ] Prepare discussion points for each challenge
- [ ] Review insider profiles to connect techniques to scenarios

### During Class

**Pacing Guidance:**
- Initial Analysis: 15 minutes
- Challenge 1.1.1: 20 minutes (good for live coding demonstration)
- Challenge 1.1.2: 15 minutes
- Challenge 1.1.3: 20 minutes (visualization discussion)
- Challenge 1.1.4: 25 minutes (statistical concepts review)
- Challenge 1.1.5: 15 minutes
- **Total:** ~110 minutes (1hr 50min)

**Teaching Moments:**

1. **Challenge 1.1.1 (Statistical Anomalies):**
   - Discuss: "Why use mean instead of median?"
   - Discuss: "Should we use 1, 2, or 3 standard deviations?"
   - Emphasize: Context matters (shift work vs. malicious activity)

2. **Challenge 1.1.4 (Suspicious Gaps):**
   - Highlight false positive problem (weekend gaps)
   - Discuss how to improve detection logic
   - Connect to Challenge 1.1.5 (weekend sessions)

3. **Challenge 1.1.5 (Weekend Work):**
   - Ask: "Is weekend work always suspicious?"
   - Discuss: How to differentiate legitimate vs. malicious
   - Emphasize need for correlation with other indicators

### After Class

- [ ] Assign homework: Apply techniques to device.csv
- [ ] Optional extension: Combine logon + device data for richer analysis
- [ ] Prepare for Module 4: Psychometric data integration

---

## Claude Code Integration Opportunities

Based on the integration guide created earlier, here are specific ways Claude Code could enhance this module:

### 1. **Debugging Checkpoint**
Add intentional bug in Challenge 1.1.4:
```python
# Buggy version (division by zero when std_gap is 0)
logon_df['is_outlier_gap'] = logon_df['gap_hours'] > (logon_df['avg_gap'] + 3 * logon_df['std_gap'])
```

Students use Claude to:
- Identify edge case
- Explain why it fails
- Suggest robust solution

### 2. **Alternative Approaches Lab**
After Challenge 1.1.3, add:
```markdown
🔍 **Explore with Claude:**
You created a heatmap using seaborn. Ask Claude to show you:
1. How to create the same visualization with matplotlib only
2. An interactive version using plotly
3. Trade-offs of each approach
```

### 3. **Security-to-Code Translation**
Add exercise:
```markdown
📝 **Challenge 1.1.6 (with Claude):**
Behavioral Indicator: "Detect users who log in from unusual locations while maintaining normal time patterns"

Use Claude to:
1. Identify what additional data you'd need (IP, geolocation)
2. Design the detection logic
3. Implement and test
```

### 4. **Investigation Coaching**
Add guided investigation:
```markdown
🔎 **Investigation Exercise:**
You've flagged DTAA/CLB0995 for 11 weekend sessions.

Work with Claude to:
1. Build a timeline of their weekend activity
2. Determine if patterns are consistent or evolving
3. Identify what additional logs would help
4. Generate an investigation report template
```

---

## Files Generated During Testing

1. `test_module_03.py` - Automated test script
2. `test_module_03_top_users.png` - Initial analysis visualization
3. `test_module_03_challenge_1.png` - Anomaly detection chart
4. `test_module_03_challenge_3.png` - Weekly heatmap
5. `Module_03_Test_Report.md` - This report

---

## Technical Dependencies Verified

All required libraries are available:
- ✅ pandas (for data manipulation)
- ✅ matplotlib (for visualization)
- ✅ seaborn (for heatmaps)
- ✅ datetime (for temporal analysis)
- ✅ numpy (for numerical operations)

---

## Conclusion

Module 03 is **production-ready** with no critical issues found.

**Strengths:**
- All code executes correctly
- Realistic dataset (850K events, 1,000 users)
- Progressive skill building
- Direct application to insider threat scenarios
- Excellent visualization integration

**Minor Enhancements Suggested:**
- Weekend-aware logic in Challenge 1.1.4
- PC matching in session length calculation
- Claude Code integration opportunities

**Estimated Student Completion Time:** 110 minutes (with discussion)

**Overall Assessment:** ⭐⭐⭐⭐⭐ (Excellent - ready for delivery)

---

## Next Steps

- [ ] Test Module 04: Applying Human Reliability Programs
- [ ] Review integration of all Day 1 modules
- [ ] Prepare instructor guide with teaching notes
- [ ] Create student handout with key formulas and techniques
