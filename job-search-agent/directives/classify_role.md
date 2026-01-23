# Classify Role - Classification and Auto-Skip Rules

## Objective
Apply consistent classification thresholds and auto-skip rules to prevent wasting time on poor-fit roles, regardless of score.

## Classification Thresholds

Based on total score (0-25 scale), classify each role into one of three categories:

### Tier 1: Pursue Aggressively (22-25 points)

**Characteristics:**
- Top 5% of all roles
- Strong alignment across all scoring categories
- High probability of mutual fit
- Worth significant time investment

**Action Items:**
- Customize resume for the role
- Write tailored cover letter
- Research company thoroughly
- Apply within 24-48 hours
- Set up job alerts for company
- Check for internal referrals/connections

**Time Investment:** 2-3 hours per application

### Tier 2: Selective Apply - Low Expectation (18-22 points)

**Characteristics:**
- Top 20% of roles
- Good fit with some trade-offs or gaps
- Worth applying but manage expectations
- Moderate time investment justified

**Action Items:**
- Use standard tailored resume
- Brief company research
- Apply within 1 week
- Standard application materials

**Time Investment:** 30-60 minutes per application

### Tier 3: Skip (Below 18 points)

**Characteristics:**
- Below threshold for time investment
- Significant gaps or misalignment
- Better opportunities likely exist
- Not worth pursuing

**Action Items:**
- Archive for future reference
- No application unless job search exceeds 6 months

**Time Investment:** 0 minutes

## Auto-Skip Criteria

**CRITICAL:** Even if a role scores 18+, automatically skip if ANY of these criteria are met.

### Auto-Skip #1: Sales/Business Development Focus

**Triggers:**
- Primary focus on sales enablement
- Revenue operations role
- Business development program management
- Pre-sales or post-sales technical program management
- "GTM" (Go-to-market) is primary focus

**Why Skip:**
- Fundamentally different skillset
- Not delivery-focused
- Compensation tied to sales performance

**Example Titles to Skip:**
- "Sales Operations Program Manager"
- "Revenue Program Manager"
- "GTM Program Manager" (unless clearly product delivery)
- "Partner Program Manager" (business development)

### Auto-Skip #2: HR Operations/People Enablement

**Triggers:**
- Primary focus on HR systems or processes
- Talent operations
- People program management
- Internal employee-facing systems (not product)
- HRIS implementation

**Why Skip:**
- Different domain expertise required
- Limited technical program focus
- Not software delivery

**Example Titles to Skip:**
- "People Operations Program Manager"
- "Talent Program Manager"
- "HR Systems Program Manager"
- "Employee Experience Program Manager"

### Auto-Skip #3: Deep Technical Implementation

**Triggers:**
- Hands-on coding or scripting required daily
- Infrastructure as Code (IaC) primary responsibility
- System administration duties
- Direct platform configuration ownership
- "DevOps Engineer" with program management label

**Why Skip:**
- Too technical for background
- Not delivery coordination
- Requires daily hands-on technical work

**Example Titles to Skip:**
- "Technical Program Manager - Platform Engineering" (if hands-on)
- "DevOps Program Manager" (if infrastructure-focused)
- "Site Reliability Program Manager" (if on-call rotation)

### Auto-Skip #4: Security Clearance Required

**Triggers:**
- Active security clearance required
- TS/SCI clearance mentioned
- Government/defense contractor role requiring clearance
- "Must have clearance" in requirements

**Why Skip:**
- Don't have clearance
- Can't start without it
- Process takes 6-12 months

**Example Phrases to Skip:**
- "Active TS/SCI required"
- "Must possess Secret clearance"
- "Clearance required to start"

### Auto-Skip #5: Required Certification Not Held

**Triggers:**
- PMP certification listed as "required" (not preferred)
- Specific vendor certification required (e.g., AWS Certified Solutions Architect)
- Industry-specific certification required (e.g., CISSP for security)
- "Must have" language around certifications

**Why Skip:**
- Can't meet hard requirement
- Likely ATS filter
- Indicates inflexible hiring process

**Note:** If certification is "preferred" or "nice to have," do NOT auto-skip.

### Auto-Skip #6: Geographic Constraint Violation

**Triggers:**
- On-site required in non-target location
- No remote option
- Location not "Remote US" or "Houston, TX"
- Relocation required with no assistance

**Why Skip:**
- Can't/won't relocate
- Not worth commute or move
- Better remote options exist

**Exception:** If compensation is $225K+ and role is otherwise perfect (23+), ask user before auto-skipping.

## Technical Platform Ownership Gate

**Special Classification:** Roles triggering this gate are capped at 14/25 and automatically skip.

### Gate Triggers (2+ YES = Cap at 14/25)

1. **Managing IT Engineers Directly**
   - Direct reports are software engineers, SREs, or DevOps engineers
   - "Build and lead the platform engineering team"
   - People management of technical staff

2. **Final Authority on Platform Configuration/Architecture**
   - "Own the technical architecture"
   - Final decision-maker on platform design
   - "Responsible for platform strategy"

3. **Platform Reliability/Uptime Accountability**
   - On-call rotation for platform issues
   - SLAs/SLOs are your metrics
   - "Ensure 99.9% uptime"

4. **Day-One Technical Platform Expertise Required**
   - "Must have deep experience with Kubernetes"
   - "Expert-level AWS/Azure/GCP knowledge required"
   - "Hands-on Docker/Terraform experience required"

5. **Hands-On Technical Implementation Ownership**
   - Write IaC code regularly
   - Configure CI/CD pipelines directly
   - "Roll up sleeves and implement solutions"

### How to Apply Gate

1. Read job description carefully
2. Count YES answers to the 5 criteria
3. If 2+ YES: Cap score at 14/25, mark as "Technical Platform Ownership," auto-skip
4. If 0-1 YES: Proceed with normal scoring

### Borderline Cases

If unsure whether a criterion is met:
- Look for intensity signals ("primary responsibility," "day-to-day," "hands-on")
- Weak signals ("may occasionally," "work with," "coordinate") = NO
- Strong signals ("own," "responsible for," "manage team of") = YES
- When in doubt, ask user

## Classification Output Format

For each role, output classification in this format:

```markdown
**[Company Name] - [Role Title]**
- **Score:** X.X/25
- **Classification:** [Tier 1 / Tier 2 / Tier 3]
- **Auto-Skip:** [None / Reason]
- **Action:** [Pursue Aggressively / Apply with low expectation / Skip]
```

### Example Classifications

**Example 1: High Score, No Auto-Skip**
```markdown
**DataCo - Senior Program Manager, Cloud Transformation**
- **Score:** 23.5/25
- **Classification:** Tier 1 (Pursue Aggressively)
- **Auto-Skip:** None
- **Action:** Pursue Aggressively - Customize resume, apply within 24h
```

**Example 2: High Score, Auto-Skip Triggered**
```markdown
**SecurityCorp - Principal Program Manager, Federal Programs**
- **Score:** 21.0/25
- **Classification:** Would be Tier 1, but auto-skip triggered
- **Auto-Skip:** Security clearance required (TS/SCI)
- **Action:** Skip - Cannot meet clearance requirement
```

**Example 3: Moderate Score, Technical Platform Gate**
```markdown
**TechStartup - Program Manager, Platform Engineering**
- **Score:** 14/25 (capped due to technical platform ownership)
- **Classification:** Tier 3 (Skip)
- **Auto-Skip:** Technical Platform Ownership (3 criteria met)
- **Action:** Skip - Too technical, platform ownership focus
```

**Example 4: Low Score**
```markdown
**SalesCo - GTM Program Manager**
- **Score:** 16.5/25
- **Classification:** Tier 3 (Skip)
- **Auto-Skip:** Sales/BD focus
- **Action:** Skip - Sales enablement focus, not delivery
```

## Special Case: $225K+ Compensation Override

If a role meets ALL of these conditions:
1. Total compensation ≥ $225,000
2. Score would be 20+ without technical platform ownership gate
3. Only 2 platform ownership criteria met (borderline)
4. Remote US or Houston location

**Action:** Flag for user review before auto-skipping.

**Output:**
```markdown
**HighPayCo - Senior Program Manager**
- **Score:** 14/25 (capped, but see note)
- **Classification:** Tier 3, but compensation override candidate
- **Auto-Skip:** Technical Platform Ownership (2 criteria met - borderline)
- **Compensation:** $235,000
- **Action:** ASK USER - High comp may justify technical stretch
```

## Classification Consistency

### Rules for Consistency

1. **Same Role, Same Classification**
   - If you've classified this company/role before, use same classification
   - Check conversation history

2. **Similar Roles, Similar Classification**
   - Use past similar roles as calibration
   - "Senior PM at SaaS company" should classify consistently

3. **Don't Override Auto-Skip**
   - Auto-skip criteria are absolute
   - Even 25/25 score gets skipped if security clearance required

4. **Trust the Thresholds**
   - Don't bump 17.9 to 18 to change classification
   - Thresholds are intentionally firm

## Weekly Classification Review

Every Sunday, review past week's classifications:

1. **Distribution Check**
   - Tier 1: Should be ~5% of total roles
   - Tier 2: Should be ~15% of total roles
   - Tier 3: Should be ~80% of total roles

2. **Auto-Skip Frequency**
   - Track which auto-skip criteria trigger most often
   - Adjust search keywords if too many auto-skips

3. **Gate Check Accuracy**
   - Review borderline platform ownership calls
   - Calibrate understanding of criteria

## Edge Cases

### Edge Case 1: Role Description Too Vague

If you cannot determine score or classification:
- Request more information from user
- Check company website for details
- If still unclear, classify as Tier 3 (Skip) - "Insufficient information"

### Edge Case 2: Conflicting Signals

If role has both strong positive and strong negative signals:
- Trust the scoring framework
- Don't inflate score due to excitement about positive signals
- Score each category independently
- Let the math determine classification

### Edge Case 3: Internal Referral for Low-Scoring Role

If someone offers a referral for a Tier 3 role:
- Classification doesn't change
- But may be worth applying anyway (referral changes probability)
- Note: "Tier 3, but referral available - ask user"

### Edge Case 4: Dream Company, Wrong Role

If it's a target company but role scores Tier 3:
- Don't inflate score
- Classify honestly
- Note: "Tier 3, but monitor company for better-fit roles"
- Set up company job alerts

## Remember

**Classification is about resource allocation, not judgment.**

- Tier 3 doesn't mean it's a "bad role"
- It means it's not a good fit for YOU
- Focus energy on Tier 1-2 roles
- Don't waste time on poor fits

**The goal: Maximize ROI on application time.**
