# Module 01: Student Learning Log
## Course Introduction - Jupyter, Python, and AI Integration

**Student Profile:** Alex Thompson, Security Analyst
**Background:** 3 years in IT security, familiar with basic scripting but new to Python and Jupyter
**Date:** 2025-10-19
**Start Time:** 9:00 AM

---

## Pre-Module Expectations

**What I hope to learn:**
- How to use Jupyter notebooks effectively
- Python basics for data analysis
- How to leverage AI tools (Copilot/Claude Code) in my workflow

**Concerns:**
- Never used Jupyter before (mostly worked in PowerShell/Bash)
- Python experience is minimal (mostly read code, not written)
- Not sure how AI assistants fit into a security analysis workflow

---

## Session Log

### 9:00 AM - Module Start: Introduction (Cell 0)

**Content:** Course overview and module list for Day 1

**Notes:**
- Clear structure: 4 modules total for Day 1
- This module covers: Jupyter, Python, Copilot integration
- Nice tip about Shift+Enter to run cells
- Topics: Markdown cells, Code cells, Python basics

**Time spent:** 2 minutes

**Feeling:** Excited to get started, structure looks clear

---

### 9:02 AM - Basic Features of Jupyter (Cells 1-2)

**Content:** Overview of Jupyter features and cell editing

**Notes:**
- Code cells vs Markdown cells - makes sense
- Double-click to edit, Shift+Enter to execute and move to next
- Reminds me of VS Code but more interactive
- Inline visualizations sound useful for analysis

**Aha Moment #1:** "Jupyter is like a lab notebook - mix documentation with live code. This is perfect for documenting security investigations!"

**Time spent:** 3 minutes

**Cumulative time:** 0:05

---

### 9:05 AM - Understanding Markdown (Cell 3)

**Content:** Markdown syntax guide

**Notes:**
- Headings with `#`, `##`, `###`
- Lists with `-` or `*`
- Bold with `**`, italic with `*`
- Code blocks with backticks
- Links and images

**Observation:** I use Markdown in GitHub READMEs, so this is familiar. Good to know Jupyter supports it.

**Time spent:** 5 minutes

**Cumulative time:** 0:10

---

### 9:10 AM - Exercise: Create Your Profile (Cell 4)

**Content:** Instructions to create a Markdown profile

**Notes:**
- Asks for:
  1. Name as heading
  2. Short introduction paragraph
  3. Skills list
  4. Education table

**Action:** Looking at Cell 5 to see the example...

**Time spent:** 2 minutes

**Cumulative time:** 0:12

---

### 9:12 AM - Example Profile Analysis (Cell 5)

**Content:** Completed profile example for "Christopher 'Kr1spY BurR1t0' Spirito"

**Notes:**
- Nice example showing all the formatting
- Table syntax: `| Column | Column |` with `|---|---|` separator
- Bullet lists with `-`
- The instructor has a fun writing style ("Jesuit Hacker", "Exploring German trails")

**Thought:** I could adapt this template for my profile if I needed to introduce myself to the class.

**Decision:** I'll skip creating my own profile since this is a solo learning session, but I understand how to do it now.

**Time spent:** 3 minutes

**Cumulative time:** 0:15

---

### 9:15 AM - Insider Threat Notes (Cell 6)

**Content:** Quick notes about insider threats

**Notes:**
- "Insider Threat is a Challenging Problem" - validates why I'm taking this course
- Expert mentioned: Landers
- Python is helpful for analysis

**Observation:** This feels like lecture notes someone took during class. Good reminder of the course focus.

**Time spent:** 1 minute

**Cumulative time:** 0:16

---

### 9:16 AM - Student Attendance Tracker Template (Cell 7)

**Content:** Template table for tracking student attendance

**Notes:**
- Another Markdown table example
- Columns: Student Name, Age, Height, Is Student, Arrival Time, Notes
- Includes summary section

**Thought:** This is probably used during in-person training. Not relevant to me right now, but shows how versatile Markdown tables can be.

**Time spent:** 1 minute

**Cumulative time:** 0:17

---

### 9:17 AM - Python Basics Overview (Cell 8)

**Content:** Introduction to Python fundamentals

**Notes:**
- Variables: `x = 10`
- Functions: `def greet(name): return f"Hello, {name}!"`
- Loops: `for i in range(5): print(i)`
- Libraries mentioned: NumPy, Pandas, Matplotlib

**Feeling:** This is review for me, but good to see the syntax refresher. I've read Python before but rarely written it from scratch.

**Time spent:** 3 minutes

**Cumulative time:** 0:20

---

### 9:20 AM - Python Variables Practice (Cell 9)

**Content:** Code cell with variable assignments

**Action:** Executing the cell...

```python
name = "Tennessee Titans of Tech"
age = 25
height = 1.75
is_student = True
```

**Output:** (No output - just variable assignments)

**Notes:**
- Boolean values: `True` (capitalized in Python, unlike JavaScript)
- String, int, float, bool types demonstrated
- No type declarations needed (dynamic typing)

**Time spent:** 2 minutes

**Cumulative time:** 0:22

---

### 9:22 AM - Python Functions Practice (Cell 10)

**Content:** Multiple function definitions and calls

**Action:** Executing the cell...

**Output:**
```
Hello, Tennessee Titans of Tech! Thanks for coming to my class.
The area of the circle with radius 10 is: 314.16
The number 10 is even: True
The factorial of 5 is: 120
The reversed string is: !dlroW ,olleH
```

**Notes:**
- `greet()` function uses f-strings for formatting
- `calculate_area()` imports math module for pi
- `is_even()` uses modulo operator `%`
- `factorial()` uses recursion (elegant!)
- `reverse_string()` uses slicing `[::-1]`

**Aha Moment #2:** "Python's string slicing is incredibly concise. In PowerShell I'd need multiple lines for string reversal."

**Issue Spotted:** In the `calculate_area()` function, there's a `print()` statement with unreachable code (line after `return`). This won't cause an error but it's dead code.

**Time spent:** 7 minutes

**Cumulative time:** 0:29

---

### 9:29 AM - Base64 Encoding Example (Cell 11)

**Content:** Base64 encoding and decoding examples

**Action:** Executing the cell...

**Output:**
```
Encoded string: SGVsbG8sIFdvcmxkIQ==
Decoded string: Hello, World!
Encoded binary data: b'iVBORw0KGgo='
Decoded binary data: b'\x89PNG\r\n\x1a\n'
```

**Notes:**
- `base64.b64encode()` takes bytes, returns bytes
- Need to `.encode("utf-8")` strings before encoding
- PNG header shown as example (`\x89PNG`) - I've seen this in file analysis!
- Round-trip encoding/decoding works perfectly

**Security Context:** Base64 is often used in:
- Obfuscating malicious payloads
- Encoding credentials in HTTP Basic Auth
- Data exfiltration (encoding files for transmission)

**Thought:** This is directly applicable to my work analyzing suspicious network traffic.

**Time spent:** 5 minutes

**Cumulative time:** 0:34

---

### 9:34 AM - Python Loops and Dictionaries (Cell 12)

**Content:** More advanced Python constructs

**Action:** Executing the cell...

**ERROR:**
```python
# Line 20 has a syntax error:
print(number +
total_sum += number
```

**Issue:** Incomplete `print()` statement - looks like a copy/paste error or incomplete edit.

**Notes:**
- Lists: `fruits = ["apple", "banana", ...]`
- For loops: `for fruit in fruits: print(fruit)`
- Dictionaries: `{"name": name, "age": age, "height": height}`
- Range loops: `for i in range(2, 100, 2)` (even numbers)

**Action:** I understand the intent here. The code is trying to demonstrate loops and dictionaries, but there's a syntax error. If this were a real class, I'd raise my hand.

**For now:** I'll note the error and move on. The core concepts are clear:
- Lists use square brackets
- Dictionaries use curly braces with key:value pairs
- For loops can iterate over collections or ranges

**Time spent:** 5 minutes (including troubleshooting)

**Cumulative time:** 0:39

---

### 9:39 AM - Matplotlib Introduction (Cell 13)

**Content:** Overview of Matplotlib library

**Notes:**
- Used for static, interactive, and animated visualizations
- Supports: line plots, bar plots, scatter plots, histograms
- Highly customizable (axes, labels, titles, colors)
- Integrates with NumPy, Pandas
- Can save plots in various formats

**Thought:** We use mostly commercial SIEM visualizations at work. Matplotlib gives us programmatic control - could be useful for custom threat intelligence dashboards.

**Time spent:** 3 minutes

**Cumulative time:** 0:42

---

### 9:42 AM - Matplotlib Practice (Cell 14)

**Content:** Multiple plot examples (line, bar, scatter)

**Action:** Executing the cell...

**Notes:**
- Code includes multiple datasets:
  - Basic x/y line plot
  - Ocean wave simulation
  - Mountain profile
  - **Coastline of Florida** (100 points with sin wave + random noise)
- Most plots are commented out, only coastline plot runs

**Output:** Three plots displayed:
1. Coastline plot (wavy blue line with scatter markers)
2. Bar chart (categories A-D with green bars)
3. Scatter plot (red points)

**Aha Moment #3:** "The coastline uses `np.random.normal()` to add noise to a sine wave - this is exactly how we could simulate network jitter or anomalous traffic patterns!"

**Observations:**
- `plt.xlabel()`, `plt.ylabel()`, `plt.title()` for labels
- `plt.legend()` shows labels
- `plt.show()` displays the plot
- Color and marker customization is straightforward

**Time spent:** 8 minutes

**Cumulative time:** 0:50

---

### 9:50 AM - GitHub Copilot Introduction (Cell 15)

**Content:** Why use GitHub Copilot in VS Code

**Notes:**
**For Markdown:**
- Quick formatting suggestions
- Content templates
- Error reduction

**For Code:**
- Context-aware completions
- Debugging assistance
- Learning tool for new libraries
- Reduces boilerplate code

**Thought:** I've heard of Copilot but haven't used it. This course seems to encourage AI assistance rather than treating it as "cheating." Interesting pedagogical approach.

**Connection to Claude Code:** The module overview mentioned "Copilot Integration" but I'm using Claude Code instead. Similar concepts - AI-assisted development.

**Time spent:** 4 minutes

**Cumulative time:** 0:54

---

### 9:54 AM - Code Generation Example (Cell 16)

**Content:** Skeleton functions showing Copilot suggestions

**Notes:**
- `calculate_area()` - already saw this earlier
- `calculate_perimeter()` - rectangle perimeter formula
- Comment suggests: "Add your function here"

**Observation:** This cell demonstrates what Copilot might suggest, but in a static notebook. In a real IDE with Copilot/Claude Code, I'd type partial code and get live suggestions.

**Time spent:** 2 minutes

**Cumulative time:** 0:56

---

### 9:56 AM - Copilot Exercise Prompt (Cell 17)

**Content:** Prompt to generate buggy functions

```python
# Generate (4) Python Functions that have subtle bugs in them for me to fix.
```

**Notes:** This is a placeholder for an interactive exercise with an AI assistant.

**What I'd do with Claude Code:**
1. Ask: "Generate 4 Python functions with subtle bugs for debugging practice"
2. Review the buggy code
3. Fix each bug
4. Test the corrected functions

**Example bugs I might expect:**
- Off-by-one errors in loops
- Integer division vs float division
- Mutable default arguments
- Incorrect boolean logic

**Time spent:** 3 minutes

**Cumulative time:** 0:59

---

### 9:59 AM - Modbus Log Generation Exercise (Cells 18-20)

**Content:** AI-assisted log file generation

**Cell 18 - Instructions:**
Detailed prompt for generating Modbus protocol logs:
- Date range: 2025-05-01 12:30am to 2025-05-02 12:18am
- Systems: Master (.10), Slave (.20), Unauthorized Source (.100)
- Function codes: 0x03, 0x06, 0x08, 0x10
- Example log format provided
- Write to `logs/modbus_audit.log`

**Cell 19 - First Implementation:**
- 3 systems defined
- 4 function codes mapped
- Generates random log entries with timestamps
- Level = WARNING for unauthorized source

**Cell 20 - Improved Implementation:**
- Adds 4th system: Historian (.30)
- Function code names commented out (cleaner logs)
- Otherwise identical logic

**Action:** I'd run Cell 20 to generate the log file...

**Notes:**
- Uses `datetime` for timestamp generation
- `random.randint()` for realistic data values
- Conditional logic for unauthorized access attempts
- File I/O with context manager (`with open()`)

**Aha Moment #4:** "This is a perfect example of synthetic data generation for testing detection rules! I could adapt this for Windows Event Logs or firewall logs."

**Security Context:** Modbus is an industrial control system protocol. Monitoring for unauthorized function codes (like 0x08 Diagnostic from .100) is critical for OT security.

**Time spent:** 12 minutes

**Cumulative time:** 1:11

---

### 10:11 AM - Log File Ingestion (Cell 22)

**Content:** Pandas-based log parsing

**Action:** Executing the cell...

**Code Analysis:**
- Reads `logs/modbus_audit.log`
- Uses regex pattern with named groups: `(?P<timestamp>...)`, `(?P<level>...)`, etc.
- `re.VERBOSE` flag allows multi-line regex with comments
- Creates DataFrame from parsed records
- Converts timestamp to datetime objects
- Normalizes function codes to lowercase

**Output:** DataFrame with 100 rows, 16 columns showing:
- First 5 entries
- Columns: timestamp, level, src_ip, dst_ip, function, etc.
- Many columns are None (specific to function type)

**Aha Moment #5:** "Regular expressions can parse unstructured logs into structured data frames! This is how we could ingest SIEM logs for custom analysis."

**Notes:**
- Optional groups in regex: `(?:...)?` means the field might not exist
- `df.head(100)` shows first 100 rows (default is 5)
- Pandas automatically handles missing values as None/NaN

**Time spent:** 10 minutes

**Cumulative time:** 1:21

---

### 10:21 AM - Understanding the Data Problem (Cell 23)

**Content:** Markdown explaining the issue

**Notes:**
"Yikes! What the heck are those function codes?"

Three options presented:
1. Ask AI assistant to generate a CSV mapping
2. Create the file ourselves
3. Copy/paste documentation and let AI process it

**Approach:** Let's try option 1 (AI-generated CSV)

**Time spent:** 2 minutes

**Cumulative time:** 1:23

---

### 10:23 AM - Function Code Mapping Creation (Cell 24)

**Content:** Python code to create CSV with function code mappings

**Action:** Executing the cell...

**Code Analysis:**
- Creates list of dictionaries with:
  - Function Code (0x01, 0x02, etc.)
  - Description (with quirky beer names: "Read Coils - Lager", "Write Single Register - Wheat Beer")
  - Name (Greek gods: Zeus, Hera, Poseidon, etc.)
- Uses `csv.DictWriter` to write to file
- Outputs to `logs/modbus_function_codes.csv`

**Notes:**
- Beer names are humorous but might confuse students initially
- Greek god names seem arbitrary but memorable
- This is a **reference data dictionary** approach

**Thought:** In a real security environment, I'd use official Modbus specification codes without the creative naming. But for learning, this makes it memorable!

**Time spent:** 5 minutes

**Cumulative time:** 1:28

---

### 10:28 AM - Data Enrichment (Cell 26)

**Content:** Merging log data with function code descriptions

**Action:** Executing the cell...

**Code:**
```python
df_map = pd.read_csv("logs/modbus_function_codes.csv")
df_map['function'] = df_map['Function Code'].str.lower()
df_enriched = df_logs.merge(df_map, on="function", how="left")
df_enriched[["timestamp", "src_ip", "dst_ip", "function", "Description", "response", "Name"]].head()
```

**Output:** Enriched DataFrame showing:
```
timestamp                src_ip         dst_ip    function  Description                          Name
2025-05-01 00:30:00  192.168.1.20  192.168.1.100  0x10     Write Multiple Registers - Double IPA  Hephaestus
2025-05-01 00:32:03  192.168.1.100 192.168.1.10   0x08     Diagnostic - Amber Ale                 Ares
...
```

**Aha Moment #6:** "Data enrichment through joins! This is the same pattern used in SIEM systems to add context to raw events - like mapping IP addresses to hostnames or adding threat intelligence."

**Notes:**
- `.str.lower()` normalizes case before join
- `how="left"` keeps all log entries even if no match found
- Column selection with double brackets: `df[["col1", "col2"]]`

**Time spent:** 6 minutes

**Cumulative time:** 1:34

---

### 10:34 AM - Understanding the Merge (Cell 27)

**Content:** Explanation of case normalization and merge function

**Notes:**
**Why lowercase?**
- Avoids case-sensitivity issues (0x03 vs 0X03)
- Ensures successful join

**How merge works:**
1. `on="function"` specifies the join key
2. `how="left"` performs left join (keep all df_logs rows)
3. Matching rows from df_map are added
4. Non-matching rows get NaN values in new columns

**Comparison to SQL:**
```sql
SELECT * FROM df_logs
LEFT JOIN df_map ON df_logs.function = df_map.function
```

**Thought:** I use SQL daily at work. Pandas merge is the same concept but in Python. Good to see the parallel.

**Time spent:** 4 minutes

**Cumulative time:** 1:38

---

### 10:38 AM - Module Complete (Cell 28)

**Content:** Completion message

**Message:**
"✅ Day 1 - Module 1 Complete

You've completed the foundational modules of insider threat detection. You now understand how behavior progresses toward malicious action, how organizations can map KSAs to detection systems, and how to apply anomaly detection techniques to identify risk.

**Next Up:** Day 1 - Module 2 — Aberrant Behaviors and Continuous Monitoring"

**Wait, what?** This completion message talks about "insider threat detection," "behavior progressing toward malicious action," and "anomaly detection techniques" - but we just learned Jupyter, Python, and log parsing basics.

**Issue Identified:** The completion message seems to be copied from a different module. This module was about **tool fundamentals**, not insider threat theory.

**What we actually learned:**
1. Jupyter notebook basics (markdown, code cells)
2. Python fundamentals (variables, functions, loops, dictionaries)
3. Data visualization with Matplotlib
4. AI-assisted development concepts
5. Log file generation and parsing
6. Data enrichment with joins

**Time spent:** 2 minutes

**Cumulative time:** 1:40 (1 hour 40 minutes)

---

## Post-Module Reflection

### What I Learned

**Technical Skills:**
1. ✅ Jupyter notebook operation (edit cells, execute with Shift+Enter)
2. ✅ Markdown formatting (headings, lists, tables, code blocks)
3. ✅ Python basics (variables, functions, loops, data structures)
4. ✅ Matplotlib plotting (line, bar, scatter plots)
5. ✅ Pandas data manipulation (DataFrame creation, merging)
6. ✅ Regular expressions for log parsing
7. ✅ CSV file I/O
8. ✅ Data enrichment patterns (left joins)

**Conceptual Understanding:**
1. AI-assisted development workflow (Copilot/Claude Code integration)
2. Synthetic data generation for testing
3. Log ingestion and enrichment pipeline
4. Modbus protocol basics (industrial control systems)

### Issues Encountered

**Issue #1: Syntax Error in Cell 12**
- **Location:** Cell 12, line 20
- **Problem:** Incomplete print statement
  ```python
  print(number +
  total_sum += number
  ```
- **Impact:** Cell won't execute properly
- **Severity:** Medium (prevents learning about loops/dictionaries)
- **Fix needed:** Complete the print statement or remove it

**Issue #2: Misleading Completion Message**
- **Location:** Cell 28
- **Problem:** Completion text references insider threat concepts not covered in this module
- **Impact:** Student confusion about what was learned
- **Severity:** Low (cosmetic)
- **Fix needed:** Update completion message to reflect actual module content

**Issue #3: Dead Code in Cell 10**
- **Location:** Cell 10, line after `return` in `calculate_area()`
- **Problem:** Unreachable print statement
- **Impact:** None (code still works, just confusing)
- **Severity:** Low
- **Fix needed:** Remove unreachable code

### Aha Moments

1. **Jupyter as Lab Notebook:** Mixing documentation with live code is perfect for documenting security investigations
2. **Python String Slicing:** `[::-1]` for string reversal - incredibly concise compared to other languages
3. **Synthetic Data for Testing:** Random log generation is perfect for testing detection rules
4. **Regex for Log Parsing:** Unstructured logs → structured DataFrames
5. **Data Enrichment Pattern:** Same pattern as SIEM systems (adding context to raw events)
6. **Visualization for Analysis:** Matplotlib gives programmatic control vs commercial tools

### Time Breakdown

| Section | Time | Cumulative |
|---------|------|------------|
| Introduction & Jupyter Basics | 5 min | 0:05 |
| Markdown Syntax & Exercise | 10 min | 0:15 |
| Python Fundamentals | 22 min | 0:37 |
| Matplotlib Visualization | 11 min | 0:48 |
| Copilot/AI Integration Intro | 11 min | 0:59 |
| Modbus Log Generation | 12 min | 1:11 |
| Log Parsing & Enrichment | 27 min | 1:38 |
| Module Completion | 2 min | 1:40 |

**Total Time:** 1 hour 40 minutes

### Student Self-Assessment

**Skills Confidence (1-5 scale):**
- Jupyter notebook operation: 5/5 (comfortable)
- Markdown formatting: 5/5 (already familiar)
- Python basics: 4/5 (need more practice with dictionaries)
- Matplotlib plotting: 3/5 (can read examples, need practice creating)
- Pandas DataFrames: 3/5 (understand concept, need more hands-on)
- Regular expressions: 2/5 (can read them, struggle to write from scratch)

**What I'd change about this module:**
1. Add an exercise to create my own simple plot (not just run examples)
2. Fix the syntax error in Cell 12
3. More explanation of the regex pattern in Cell 22 (it's complex!)
4. Update the completion message to match module content

**What worked well:**
1. Clear progression from simple to complex
2. Realistic example (Modbus log analysis) ties everything together
3. Mix of explanation and hands-on code
4. AI integration is forward-thinking

### Readiness for Module 2

**Feeling:** Confident and ready

**Prerequisites met:**
- ✅ Can navigate Jupyter notebooks
- ✅ Understand basic Python syntax
- ✅ Can read and execute code cells
- ✅ Understand data visualization basics
- ✅ Familiar with AI-assisted development concept

**Outstanding questions:**
- When do we actually learn insider threat concepts? (Cell 28 mentioned them)
- Will we dive deeper into regex patterns?
- How do these tools apply to real insider threat detection?

**Next steps:** Proceed to Module 02: Aberrant Behaviors and Continuous Monitoring

---

## Overall Module Rating

**Content Quality:** ⭐⭐⭐⭐ (4/5)
- Excellent coverage of fundamentals
- Realistic example with Modbus logs
- -1 for syntax error and misleading completion message

**Pedagogical Approach:** ⭐⭐⭐⭐⭐ (5/5)
- Clear progression
- Hands-on learning
- AI integration encouragement
- Mix of theory and practice

**Relevance to Security:** ⭐⭐⭐⭐ (4/5)
- Log parsing is directly applicable
- Data enrichment is core SIEM concept
- -1 for not connecting to insider threat theme yet

**Overall:** ⭐⭐⭐⭐ (4/5)

**Recommendation:** Fix syntax error in Cell 12, update completion message, then APPROVE for student delivery.

---

**End of Module 01 Learning Log**
**Next:** Module 02 - Aberrant Behaviors and Continuous Monitoring
**Session End Time:** 10:40 AM
