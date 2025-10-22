# Module 02 Implementation Guide
## Dual-Assistant Learning Pattern Integration

**File:** `Day_1/02_Aberrant_Behaviors_and_Continous_Monitoring.ipynb`
**Cells to Add:** 1 new cell
**Location:** Insert after Cell 15 (Exercise 5 cost optimization code), before Cell 16 (synthetic population exercise)
**Estimated Student Time:** 8 minutes

---

## 📍 Where to Insert

**Current structure:**
- Cell 14: "Exercise 5: Optimize for Cost – Not Just Accuracy" (Markdown)
- Cell 15: Cost optimization code (Code - plots threshold vs. total cost)
- **➡️ INSERT NEW CELL HERE ⬅️**
- Cell 16: "Exercise: Create a Synthetic Screening Population" (Markdown)

---

## 📝 New Cell (Markdown)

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

## ✅ Testing Checklist

After inserting the cell:

- [ ] Cell inserted in correct location (after Cell 15)
- [ ] Cell type set to Markdown
- [ ] Notebook still executes without errors
- [ ] Cell numbering updates automatically
- [ ] Students can complete the dual-tool exercise in ~8 minutes
- [ ] Exercise reinforces the Copilot (speed) vs Claude Code (understanding) pattern

---

## 📊 Expected Student Outcomes

After completing this cell, students should be able to:

1. ✅ Apply the dual-tool pattern to statistical/security code
2. ✅ Use Copilot for fast function implementation
3. ✅ Use Claude Code to explain cost-benefit analysis in security
4. ✅ Explore alternative approaches (time-based, severity-weighted costs)
5. ✅ Connect statistical concepts to real-world SOC decision-making

---

## 🎯 Integration Notes

**Why after Cell 15:**
- Students just completed cost optimization exercise
- Perfect context to explore WHY the cost ratio matters
- Claude can explain the statistical reasoning behind threshold selection
- Builds on the dual-tool pattern introduced in Module 01

**Connection to security analysis:**
- False negative vs. false positive trade-off is fundamental to SOC operations
- Cost ratios drive real-world alert tuning decisions
- Alternative models (time-based, severity-weighted) are used in production systems

---

## 📝 Implementation Steps

1. **Open** `Day_1/02_Aberrant_Behaviors_and_Continous_Monitoring.ipynb` in VS Code
2. **Navigate** to Cell 15 (the cost optimization code with plot)
3. **Insert** 1 new Markdown cell after Cell 15
4. **Copy-paste** the content from above into the cell
5. **Save** the notebook
6. **Test** by running "Restart Kernel & Run All"
7. **Verify** all cells execute and numbering is correct

---

**Status:** ✅ Ready to implement
**Estimated time:** 5 minutes to insert cell
