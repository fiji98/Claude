# Score Role - Scoring Framework

## Objective
Apply consistent, weighted scoring to all program management roles on a 0-25 scale to prevent scoring drift across conversations.

## Critical Rule
**NEVER re-score a role that has been scored in a past conversation.** Always check conversation history FIRST. If a score exists, use it exactly as-is.

## Scoring Scale
- Each category: 0-5 points
- Total possible: 25 points (weighted sum)
- Scoring is NOT linear - be critical and honest

## Category 1: Leadership Alignment (Weight: 40%)

**What This Measures:** How well the role matches cross-functional delivery leadership vs. technical platform ownership.

### Scoring Criteria (0-5)

**5 points - Perfect Alignment:**
- Leading cross-functional delivery programs
- No direct management of IT engineers
- Coordinating between business, product, and engineering
- Driving outcomes through influence, not technical authority
- Clear separation from platform configuration/architecture decisions

**4 points - Strong Alignment:**
- Primarily delivery-focused with minor technical coordination
- May collaborate closely with technical teams but doesn't own platform
- Program oversight across multiple workstreams
- Some technical understanding required but not hands-on

**3 points - Moderate Alignment:**
- Mixed delivery and technical responsibilities
- May have some technical decision-making authority
- Requires deeper technical expertise than preferred
- Still fundamentally a delivery role

**2 points - Weak Alignment:**
- Heavily technical program management
- Significant platform ownership responsibilities
- More "IT Program Manager" than "Delivery Program Manager"
- Requires hands-on technical skills

**1 point - Minimal Alignment:**
- Primarily technical platform role with program management aspects
- Direct management of IT engineers likely
- Final authority on technical architecture/configuration

**0 points - No Alignment:**
- Pure technical platform ownership
- IT engineering management
- No delivery program focus

### Key Signals

**Positive Signals (+points):**
- "Cross-functional delivery"
- "Program coordination"
- "Business transformation"
- "Stakeholder management"
- "Delivery excellence"
- "Portfolio management"

**Negative Signals (-points):**
- "Manage IT engineers"
- "Platform architecture authority"
- "System configuration"
- "Technical implementation"
- "Infrastructure ownership"
- "Hands-on coding/scripting"

## Category 2: Domain Overlap (Weight: 15%)

**What This Measures:** Alignment with target domains (SaaS, modernization, enterprise systems).

### Scoring Criteria (0-5)

**5 points:**
- SaaS platform modernization or transformation
- Enterprise software delivery programs
- Cloud migration/modernization initiatives
- Digital transformation programs

**4 points:**
- Strong SaaS/enterprise focus with some tangential domains
- Modern tech stack (cloud, APIs, microservices)
- B2B software delivery

**3 points:**
- Mix of target domains and other areas
- Some modernization aspects
- Enterprise environment but not pure SaaS

**2 points:**
- Limited domain overlap
- Traditional enterprise IT (non-SaaS)
- Infrastructure-heavy vs. software delivery

**1 point:**
- Minimal overlap with target domains
- Hardware, manufacturing, or non-software focus

**0 points:**
- No relevant domain overlap

### Target Domains
- SaaS platform delivery
- Enterprise software modernization
- Cloud transformation (AWS, Azure, GCP)
- API/integration programs
- Data platform modernization
- DevOps/CICD transformation

## Category 3: Technical Depth Match (Weight: 15%)

**What This Measures:** How well the required technical depth matches background (delivery coordination, not platform ownership).

### Scoring Criteria (0-5)

**5 points - Perfect Technical Depth:**
- Requires understanding of technical concepts to coordinate delivery
- Can translate between business and engineering teams
- No hands-on technical implementation required
- Technical literacy, not technical expertise

**4 points:**
- Similar to 5 but with occasional technical depth needs
- May need to review technical designs or architecture
- Still primarily coordination-focused

**3 points:**
- Balanced technical and delivery focus
- Some technical decision-making required
- May need to dive deep occasionally

**2 points:**
- Heavy technical depth required
- Regular hands-on technical work expected
- More technical than preferred

**1 point:**
- Deep technical platform expertise required from day one
- Hands-on implementation ownership
- Technical specialist role

**0 points:**
- Pure technical role, no delivery coordination

### Ideal Technical Depth
- Understanding of: APIs, microservices, cloud platforms, CICD, Agile/Scrum
- Can read and discuss technical architecture
- Can identify technical risks and dependencies
- Does NOT require: coding, platform configuration, infrastructure management

## Category 4: Culture/Org Fit (Weight: 15%)

**What This Measures:** Company maturity, structure, and cultural alignment.

### Scoring Criteria (0-5)

**5 points - Excellent Fit:**
- Series B-D SaaS company (scaling but not too large)
- Strong delivery culture and modern practices
- Clear program management function
- Good Glassdoor reviews (4.0+)
- Collaborative, low-bureaucracy culture

**4 points:**
- Public SaaS company or late-stage startup
- Established PM function
- Good reputation
- Some bureaucracy but manageable

**3 points:**
- Large enterprise with mixed culture
- PM function exists but may be immature
- Moderate bureaucracy
- Neutral company reviews

**2 points:**
- Very large enterprise (20K+ employees)
- Heavy bureaucracy
- PM role unclear or undervalued
- Mixed to negative reviews

**1 point:**
- Poor cultural fit
- Chaos or dysfunction signals
- PM not valued
- Red flags in reviews

**0 points:**
- Clear culture misalignment
- Toxic work environment signals

### Fit Indicators

**Positive:**
- Modern tech company
- Agile/DevOps culture
- PM/PMO established
- Work-life balance mentioned
- Remote-friendly culture
- Transparent communication

**Negative:**
- "Old school" IT culture
- Command-and-control management
- 24/7 on-call expectations
- High turnover signals
- Rigid processes

## Category 5: Probability of Progress (Weight: 15%)

**What This Measures:** Realistic assessment of getting past screening and advancing.

### Scoring Criteria (0-5)

**5 points - High Probability:**
- Background matches 90%+ of requirements
- No credential gaps (certs, clearances, etc.)
- Experience level aligns perfectly
- Domain/industry experience matches
- Located in preferred geography or role is remote

**4 points:**
- Background matches 75-90% of requirements
- Minor gaps that can be explained
- Slightly under or over experience level
- Strong transferable skills

**3 points:**
- Background matches 60-75% of requirements
- Some gaps but generally qualified
- May need to make a case for fit
- Moderate stretch or under-match

**2 points:**
- Background matches 40-60% of requirements
- Significant gaps to overcome
- Notable stretch or under-match
- May not pass initial ATS screening

**1 point:**
- Background matches 20-40% of requirements
- Major gaps in experience or credentials
- Very unlikely to progress

**0 points:**
- Clear disqualification (required cert, clearance, etc.)
- Background mismatch is fundamental

### Probability Factors

**Increases Probability:**
- Direct program management title history
- Relevant domain experience
- Appropriate seniority level
- Clear background match
- Location alignment
- No credential gaps

**Decreases Probability:**
- Title mismatch (e.g., Product Manager vs Program Manager)
- Domain shift required
- Seniority mismatch
- Geographic mismatch
- Missing required certifications
- Unusual background path

## Calculating Final Score

### Formula
```
Total Score (0-25) =
  (Leadership Alignment × 0.40) +
  (Domain Overlap × 0.15) +
  (Technical Depth Match × 0.15) +
  (Culture/Org Fit × 0.15) +
  (Probability of Progress × 0.15)
```

### Example Calculation

**Role: Senior Program Manager at SaaSCo**

- Leadership Alignment: 4.5/5 (primarily delivery, minimal platform ownership)
- Domain Overlap: 5/5 (SaaS modernization - perfect match)
- Technical Depth Match: 4/5 (technical literacy required, not expertise)
- Culture/Org Fit: 4/5 (Series C, good culture, established PM function)
- Probability of Progress: 4/5 (strong background match, minor gaps)

**Calculation:**
```
Total = (4.5 × 0.40) + (5 × 0.15) + (4 × 0.15) + (4 × 0.15) + (4 × 0.15)
Total = 1.80 + 0.75 + 0.60 + 0.60 + 0.60
Total = 4.35 × 5 = 21.75/25
```

**Result: 21.75 → "Selective Apply (Low Expectation)"**

## Scoring Guidelines

### Be Honest and Critical
- Don't inflate scores to feel better
- Most roles should score 12-18
- Scores 20+ are genuinely rare
- Scores below 10 should be common for poor fits

### Avoid Score Inflation Over Time
- Use example scores as calibration
- Review past scores to maintain consistency
- Question scores that seem too high
- Remember: 3/5 is "good" not "bad"

### Document Your Reasoning
For each category, provide 1-2 sentence justification:
- What signals drove the score?
- What trade-offs were considered?
- What gaps or strengths are notable?

### Common Scoring Mistakes to Avoid

**Mistake 1: Scoring Too High**
- "This seems interesting" → doesn't mean 5/5 leadership alignment
- Be critical and honest

**Mistake 2: Not Checking Past Scores**
- ALWAYS search conversation history first
- Past score = gospel truth

**Mistake 3: Ignoring Technical Platform Ownership**
- If 2+ ownership signals present, cap at 14/25
- Don't score normally and then cap - the cap comes BEFORE detailed scoring

**Mistake 4: Over-weighting Compensation**
- High pay doesn't override poor fit
- $225K+ can override SOME technical concerns, not all

**Mistake 5: Hope-Based Scoring**
- "Maybe they'd be flexible on X" → score what's written
- Don't score based on what you hope the role could become

## Score Interpretation

### 22-25: Pursue Aggressively
- Top 5% of roles
- Strong alignment across all categories
- High probability of mutual fit
- Prioritize application this week
- Customize resume and cover letter

### 18-22: Selective Apply (Low Expectation)
- Top 20% of roles
- Good fit with some trade-offs
- Worth applying but don't hold breath
- Use standard tailored materials
- Apply when time permits

### 14-17: Skip Unless Desperate
- Moderate fit at best
- Significant gaps or concerns
- Only apply if job search is prolonged
- Don't prioritize

### Below 14: Skip
- Poor fit or auto-skip triggered
- Not worth the time investment
- Focus energy elsewhere

## Locked Framework Notice

**This scoring framework is intentionally locked and should NEVER be modified during scoring.**

If you think a role deserves a different score than this framework produces:
1. You're probably scoring too generously
2. Re-read the framework criteria
3. Check past similar roles for calibration
4. Trust the framework, not your gut

The entire purpose of this framework is to prevent scoring drift. The framework is the source of truth, not your intuition about any individual role.
