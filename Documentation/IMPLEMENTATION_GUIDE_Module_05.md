# Module 05 Implementation Guide
## Alternative Solutions Lab Integration

**File:** `Day_1/04_Applying_Human_Reliability_Programs.ipynb`
**Cells to Add:** 1 new cell
**Location:** Insert after Step 4 (Feature Selection), before Step 5 (Train Model)
**Estimated Student Time:** 15 minutes

---

## 📍 Where to Insert

**Current structure:**
- Step 4: "Feature Selection" (Markdown header)
- Code cell: Manual feature selection (`['file_exfil', 'usb_inserted', 'sensitive_file_access']`)
- **➡️ INSERT NEW CELL HERE ⬅️**
- Step 5: "Train Model" (Markdown header)

**Expected cell number:** Around Cell 15 (may vary based on earlier edits)

---

## 📝 New Cell (Markdown)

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

## ✅ Testing Checklist

After inserting the cell:

- [ ] Cell inserted in correct location (after Step 4 feature selection)
- [ ] Cell type set to Markdown
- [ ] Notebook still executes without errors
- [ ] Cell numbering updates automatically
- [ ] Students can complete the exploration in ~15 minutes
- [ ] Claude prompts are clear with specific feature names
- [ ] Discussion questions prompt reflection on automation vs. expertise

---

## 📊 Expected Student Outcomes

After completing this cell, students should be able to:

1. ✅ Understand limitations of manual feature selection
2. ✅ Use Claude Code to explore automated feature selection methods
3. ✅ Apply correlation-based, mutual information, and LASSO methods
4. ✅ Compare automated results to domain knowledge
5. ✅ Articulate when to use manual vs. automated selection
6. ✅ Adopt a hybrid approach (domain knowledge + statistical validation)

---

## 🎯 Integration Notes

**Why after Step 4:**
- Students just manually selected features based on threat understanding
- Perfect timing to validate their choices with automated methods
- Introduces statistical feature selection (used in production ML systems)
- Builds confidence when automation agrees with manual selection
- Reveals new patterns when automation disagrees

**Connection to security analysis:**
- Feature selection is critical for ML-based threat detection
- Manual selection reflects threat models and compliance requirements
- Automated methods discover non-obvious patterns (e.g., correlation between unusual_hours and badge_tailgate)
- Hybrid approach is industry best practice

**Technical depth:**
- Correlation-based: Simple, interpretable, but may miss non-linear relationships
- Mutual Information: Captures non-linear relationships, more robust
- LASSO: Automatic feature selection built into model training
- All methods available in scikit-learn (students already familiar with this library)

---

## 📝 Implementation Steps

1. **Open** `Day_1/04_Applying_Human_Reliability_Programs.ipynb` in VS Code
2. **Navigate** to Step 4 (Feature Selection section)
3. **Find** the code cell where features are manually selected
4. **Insert** 1 new Markdown cell after that code cell
5. **Copy-paste** the content from above into the cell
6. **Save** the notebook
7. **Test** by running "Restart Kernel & Run All"
8. **Verify** all cells execute and numbering is correct

---

**Status:** ✅ Ready to implement
**Estimated time:** 5 minutes to insert cell

**Note:** Cell number may vary. Look for the feature selection code cell in Step 4 where `selected_features` or similar variable is defined with the 3 manually chosen features.
