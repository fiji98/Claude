# Role Classification - Standard Operating Procedure

## Objective
Categorize scored roles into clear pursuit recommendations based on scoring thresholds.

## Classification Thresholds

### Pursue Aggressively (22-25 points)
**Characteristics:**
- Strong leadership alignment (usually 4-5 in Category 1)
- Clear domain fit
- Minimal technical stretch
- Good cultural match
- Realistic probability of progress

**Action:**
- Apply within 24-48 hours
- Tailor resume (use separate Resume Optimizer agent)
- Research company thoroughly
- Prepare for interview

**Output Priority:** Top of report, flagged for immediate action

---

### Selective Apply - Low Expectation (18-22 points)
**Characteristics:**
- Decent leadership fit (usually 3-4 in Category 1)
- Some domain overlap or cultural friction
- Moderate technical stretch or probability concerns
- Could work but not ideal

**Action:**
- Apply selectively when you have bandwidth
- Don't heavily tailor unless easy wins
- Set low expectations
- Use as practice/backup options

**Output Priority:** Middle of report, secondary focus

---

### Skip (Below 18 points)
**Characteristics:**
- Weak leadership alignment (usually 0-2 in Category 1)
- Poor domain fit
- Heavy technical stretch
- Cultural misalignment
- Low probability of progress

**Action:**
- Do not apply
- Do not spend time tailoring
- Move on to better opportunities

**Output Priority:** Bottom of report or filtered out section

## Automatic Skip Criteria (Regardless of Score)

Even if a role scores 18+, automatically classify as SKIP if:

1. **Sales/Business Development Focus**
   - Revenue generation responsibility
   - Quota carrying
   - "Rainmaker" expectations
   - Client acquisition focus

2. **HR Operations / People Enablement**
   - HRIS platform ownership
   - People analytics
   - HR process design (unless delivery-focused)

3. **Deep Technical Implementation**
   - Software engineering
   - Infrastructure architecture
   - DevOps/SRE ownership
   - Database administration

4. **Security Clearance Required**
   - Unless Cody explicitly confirms eligibility

5. **Domain Certification Required**
   - PMP required (Cody is in progress, not certified yet)
   - Industry-specific certs Cody doesn't have

6. **Technical Platform Ownership**
   - Detected via gate check
   - Capped at 14/25, always Skip

## Edge Cases

### Role Scores 22+ but Has Auto-Skip Trigger
- Classification: **Skip**
- Note in output: "High score but auto-skipped due to [reason]"
- Still show score for transparency

### Role Scores 17 but Perfect Leadership Fit
- Classification: **Selective Apply (Low Expectation)**
- Note: "Borderline due to [friction area], but strong leadership alignment"

### Role Scores 23 but Posted 45 Days Ago
- Classification: **Pursue Aggressively** → downgrade to **Selective Apply**
- Note: "Strong fit but posting age suggests lower probability"

### Role is Product Manager with 20 Score
- Review Category 1 reasoning
- If delivery-focused: Keep classification
- If vision-focused: Downgrade or Skip
- Note: "Product Manager role - verify delivery vs. vision focus before applying"
