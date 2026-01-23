# Role Scoring Framework - Standard Operating Procedure

## Objective
Apply consistent, weighted scoring to evaluate job fit. Maintain absolute consistency across all conversations.

## CRITICAL RULE - NEVER VIOLATE
Before scoring ANY role:
1. Run conversation_search with company name + role title
2. **IF SCORE EXISTS:** Use that exact score (do NOT re-evaluate)
3. **IF NO SCORE EXISTS:** Apply framework below

## Scoring Framework (LOCKED - NO DEVIATIONS)

### Category 1: Leadership Alignment (40% weight)
**Score 0-5, then multiply by 0.40**

Evaluate:
- Cross-functional delivery leadership (not just task coordination)
- Program-level ownership (not just project execution)
- Senior judgment and strategic clarity
- Organizational leverage through delivery leadership
- Direction-setting authority

**Scoring Guide:**
- **5:** Senior leadership role, clear strategic authority, cross-functional coordination
- **4:** Strong program ownership, some strategic input, coordination authority
- **3:** Program management with moderate leadership, some cross-functional work
- **2:** Mostly project execution, limited leadership scope
- **1:** Task coordination, minimal leadership responsibility
- **0:** No leadership component

**Red Flags (cap at 2/5):**
- "Coordinator" or "Specialist" titles without clear leadership
- Purely tactical execution roles
- Support/enablement focus without delivery ownership

### Category 2: Domain Overlap (15% weight)
**Score 0-5, then multiply by 0.15**

Evaluate:
- SaaS, modernization, enterprise systems experience relevance
- Research, operations, B2B tech alignment
- Internal IT delivery vs. external consulting

**Scoring Guide:**
- **5:** Direct domain match (enterprise IT, SaaS modernization, B2B tech)
- **4:** Strong adjacent domain (fintech, health tech, enterprise software)
- **3:** Moderate domain overlap (tech-enabled services, operations tech)
- **2:** Weak domain connection (consumer-only, non-tech)
- **1:** Minimal domain relevance
- **0:** Completely unrelated domain

**Penalties:**
- **-2 points:** Professional services consulting / billable hours model
- **-1 point:** Pure B2C focus (unless also has B2B component)

### Category 3: Technical Depth Match (15% weight)
**Score 0-5, then multiply by 0.15**

Evaluate:
- Delivery coordination and systems thinking (good fit)
- vs. Deep engineering/infrastructure ownership (poor fit)
- vs. Technical platform ownership (automatic cap at 14/25 total)

**Scoring Guide:**
- **5:** Pure delivery leadership, no hands-on technical requirement
- **4:** Delivery leadership with light technical context (tools user, not owner)
- **3:** Balanced delivery + technical understanding
- **2:** Significant hands-on technical work expected
- **1:** Deep technical implementation focus
- **0:** Pure engineering/infrastructure role

**GATE CHECK - Technical Platform Ownership:**
If 2+ of these are TRUE, the role is **capped at 14/25 total** and automatically skipped:

1. Managing IT engineers directly?
2. Final authority on platform configuration/architecture?
3. Platform reliability/uptime accountability?
4. Day-one technical platform expertise required?
5. Hands-on technical implementation ownership?

### Category 4: Culture / Organizational Fit (15% weight)
**Score 0-5, then multiply by 0.15**

Evaluate:
- Company maturity and structure
- Pace and organizational stability
- Leadership style alignment
- Bureaucracy tolerance

**Scoring Guide:**
- **5:** Established enterprise, clear structure, stable pace, values clarity
- **4:** Mid-size with structure, growing but stable
- **3:** Scale-up phase, moderate structure, faster pace
- **2:** Early-stage startup, high ambiguity, rapid change
- **1:** Chaotic environment, constant pivots
- **0:** Complete misalignment (pure chaos or toxic culture signals)

**Positive Signals:**
- Clear org structure
- Defined processes
- Emphasis on planning and governance
- Stakeholder management focus

**Negative Signals:**
- "Move fast and break things" culture
- "Wear many hats" = no role clarity
- Constant pivots/reorgs
- "Scrappy startup" language

### Category 5: Probability of Progress (15% weight)
**Score 0-5, then multiply by 0.15**

Evaluate:
- Background alignment with requirements
- Experience level match (not over/under qualified)
- Hiring pattern indicators
- Competition level

**Scoring Guide:**
- **5:** Background perfectly aligns, clear path to interview
- **4:** Strong alignment, minor gaps that can be bridged
- **3:** Reasonable fit, some stretch areas
- **2:** Significant gaps, low probability
- **1:** Major misalignment, very unlikely
- **0:** No realistic path forward

**Automatic Blockers (score 0/5):**
- Security clearance required (unless Cody is eligible)
- Specific certification required that Cody doesn't have
- Geographic requirement that can't be met

**Penalties:**
- **-1 point:** "Unicorn" job description (10+ years in 5 different specialized areas)
- **-1 point:** Posted 30+ days ago (role may be filled or stale)

## Final Score Calculation

**Total Score = Sum of all weighted categories**
- Leadership Alignment (X/5 × 0.40)
- Domain Overlap (X/5 × 0.15)
- Technical Depth Match (X/5 × 0.15)
- Culture/Org Fit (X/5 × 0.15)
- Probability of Progress (X/5 × 0.15)

**Result:** 0-25 scale

## Special Cases

### Product Manager Roles
Acceptable when emphasizing:
- Delivery coordination and execution
- Stakeholder alignment
- Ambiguity navigation
- Cross-functional leadership

Score LOW when core focus is:
- Product vision and strategy definition
- Feature prioritization and roadmapping
- Market research and competitive analysis

### Overqualification
Treat as a **fit signal, not a penalty**. If Cody is "overqualified," it likely means strong leadership alignment. Score Leadership Alignment normally, then assess Probability of Progress for hiring likelihood.

### Compensation Override
Roles paying **$225,000+ total compensation** can override technical stretch concerns in Category 3, but still subject to technical platform ownership cap.
