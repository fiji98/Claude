# Combined Job Search (Indeed + Dice) - SKILL.md

## ⚠️ CRITICAL ENVIRONMENT REQUIREMENT

**THIS WORKFLOW ONLY WORKS IN CLAUDE iOS/WEB APP WITH MCP CONNECTORS**

Claude Code CLI environment has network restrictions that prevent:
- Direct access to Indeed.com and Dice.com job postings
- MCP connector functionality (Indeed:search_jobs, Dice:search_jobs blocked)
- Job posting validation (cannot fetch pages to check application status/dates)
- Reliable filtering of old/expired postings

**DO NOT run daily job search in Claude Code CLI** - results will contain old, expired, or closed job postings that waste application time.

**REQUIRED:** Use Claude iOS or Web app where Indeed and Dice MCP connectors are properly configured and functional.

---

## Purpose

Execute comprehensive job searches across Indeed and Dice connectors, apply consistent scoring framework, and maintain application tracking. Ensure zero scoring drift across all conversations.

## Core Documents

- Resume: /mnt/project/Cody_Moore_Resume.docx
- STAR Stories: /mnt/project/Cody_Moore_Final_Reflection_and_STAR_Stories.pdf
- Scoring Framework: Below (NEVER DEVIATE)

## Search Parameters

### Target Compensation

- Minimum: $180K+ total compensation (base + bonus)
- Override: Roles paying $225K+ can override technical stretch concerns

### Target Locations

- Remote US (primary)
- Hybrid Houston, TX (secondary)

### Job Type

- Full-time only

### Posting Recency

- Indeed: Last 72 hours (when available)
- Dice: Last 7 days (closest available filter)

### Target Keywords (Search ALL of these)

1. Senior Program Manager
1. Principal Program Manager
1. Director Program Management
1. Portfolio Manager
1. Portfolio Manager IT
1. Product Manager
1. Senior Product Manager
1. Business Program Manager
1. Operations Manager
1. Transformation Lead

## Search Execution Workflow

### Step 1: Indeed Searches

For each keyword in target list:
Indeed:search_jobs(
country_code="US",
job_type="fulltime",
location="remote",
search="[keyword]"
)

### Step 2: Dice Searches

For each keyword in target list:
Dice:search_jobs(
keyword="[keyword]",
location="Remote",
workplace_types=["Remote"],
employment_types=["FULLTIME"],
posted_date="SEVEN",
jobs_per_page=20
)

### Step 3: Consolidation and Deduplication

- Combine all results from both sources
- Remove duplicate companies/roles (same company + similar title = duplicate)
- Filter out roles below $180K threshold
- Sort by posting date (newest first)

### Step 3.5: Validate Job Postings Are Still Active (CRITICAL - STRICT ENFORCEMENT)

FOR EVERY JOB FOUND - MUST PASS ALL CHECKS:

**A. WebFetch the Actual Job Posting URL**
```
WebFetch(url="[job_url]", prompt="Extract: posting date, application status (accepting/closed), repost information, salary range")
```

**B. MANDATORY Validation Checks (ALL must pass):**

1. **Application Status Check**
   - Search posting for: "No longer accepting", "Position filled", "Closed", "Expired"
   - IF ANY found → IMMEDIATE REJECT

2. **Posting Date Check**
   - Extract actual posting date from the page
   - Calculate days since posting
   - Dice: IF > 7 days → REJECT
   - Indeed: IF > 3 days (72 hours) → REJECT

3. **Repost Age Check**
   - Search for: "Reposted X ago", "Originally posted", "Posted X months ago"
   - IF "year ago" OR "months ago" found → IMMEDIATE REJECT
   - IF "Reposted" > 7 days ago → REJECT

4. **Current Year Verification**
   - Posting must show "2026" or "days ago" or "hours ago"
   - IF shows 2025 or earlier → REJECT
   - IF shows weeks/months ago → REJECT

**C. WebSearch Secondary Verification**
```
WebSearch: "[Company] [Title] [City if applicable] posted:week"
```
- Posting MUST appear in results with recent posting indicator
- IF not found in recent search → REJECT

**D. Strict Filtering Rules**

AUTOMATIC REJECTION if ANY of these:
- ❌ "No longer accepting applications"
- ❌ "Position filled" or "Closed" or "Expired"
- ❌ Posted > 7 days ago (Dice) or > 72 hours (Indeed)
- ❌ "Reposted 1 year ago" or any "months ago" or "weeks ago"
- ❌ Shows 2025 or earlier date
- ❌ Cannot extract posting date
- ❌ WebFetch fails to load page
- ❌ URL returns 404 or error

**E. Documentation (Required for Each Job)**

For EVERY job, log:
```json
{
  "company": "...",
  "title": "...",
  "url": "...",
  "validation_status": "PASS/FAIL",
  "checks": {
    "accepting_applications": "YES/NO",
    "posting_date": "2026-01-XX or UNKNOWN",
    "days_since_posted": N,
    "repost_age": "NONE/X ago",
    "fetched_successfully": true/false
  },
  "rejection_reason": "..." (if FAIL)
}
```

**F. ZERO TOLERANCE**

- If even ONE check fails → REJECT the job
- If posting date is unclear → REJECT (assume old)
- If cannot WebFetch the page → REJECT (assume expired)
- When in doubt → REJECT

**ONLY jobs passing ALL validation checks proceed to scoring.**

**User has reported validation failures TWICE. This MUST NOT happen again.**

### Step 4: Scoring (CRITICAL - FOLLOW ABSOLUTE RULE)

FOR EVERY SINGLE ROLE:

A. Search Past Conversations FIRST
conversation_search(
query="[Company Name] [Role Title]",
max_results=3
)

B. Decision Tree

- IF SCORE EXISTS: Use that exact score, do NOT re-evaluate
- IF NO SCORE EXISTS: Proceed to Step C
- NEVER re-score a previously evaluated role

C. Score Fresh Roles Only

Gate Check - Technical Platform Ownership (2+ YES = Cap at 14/25):

1. Managing IT engineers directly?
1. Final authority on platform configuration/architecture?
1. Platform reliability/uptime accountability?
1. Day-one technical platform expertise required?
1. Hands-on technical implementation ownership?

IF 2+ YES: Cap total score at 14/25 - AUTOMATIC SKIP

IF 0-1 YES: Apply full scoring framework:

Category Scores (0-5 scale):

1. Leadership Alignment (40% weight)
- Cross-functional delivery leadership
- Program-level ownership
- Senior judgment and strategic clarity
- Organizational leverage through delivery (not hands-on technical)
- Score 0-5, then multiply by 0.40
1. Domain Overlap (15% weight)
- SaaS, modernization, enterprise systems, research, operations, B2B tech
- Professional services consulting does not equal Internal IT delivery (2-point penalty)
- Score 0-5, then multiply by 0.15
1. Technical Depth Match (15% weight)
- Delivery coordination and systems thinking
- NOT deep engineering/infrastructure ownership
- NOT technical platform ownership
- Score 0-5, then multiply by 0.15
1. Culture/Organizational Fit (15% weight)
- Company maturity, pace, structure
- Leadership style alignment
- Structured vs startup environment
- Score 0-5, then multiply by 0.15
1. Probability of Progress (15% weight)
- Background alignment
- Experience requirements match
- Hiring patterns
- Clearance requirements = automatic blocker
- Score 0-5, then multiply by 0.15

Total Score: Sum of all weighted scores (0-25 scale)

### Step 5: Classification

Scoring Thresholds:

- 22-25: Pursue Aggressively (delivery leadership roles)
- 20-21: Pursue Aggressively (with friction noted)
- 18-19: Selective Apply (Low Expectation)
- Below 18: Skip

Automatic Skip Criteria:

- Sales/business development roles (revenue generation focus)
- HR operations/people enablement roles
- Deep technical implementation roles
- Roles requiring security clearance (unless user eligible)
- Domain requiring specific certification user doesn't have

## Output Format

# COMBINED JOB SEARCH RESULTS - [Date]

Search Summary:

- Indeed: X keywords searched, Y roles reviewed
- Dice: X keywords searched, Y roles reviewed
- Total Unique Roles: Z
- Roles Meeting $180K+: N
- NEW Roles Scoring 20+: M

-----

## NEW HIGH-PRIORITY ROLES (20+)

### [Company Name] - [Role Title]

SCORE: X/25 | [Classification] | [Source: Indeed/Dice]
Location: [Location] | Compensation: [Compensation] | Posted: [Date]

Breakdown:

- Leadership Alignment: X/5 (weighted X.X)
- Domain Overlap: X/5 (weighted X.X)
- Technical Depth Match: X/5 (weighted X.X)
- Culture/Org Fit: X/5 (weighted X.X)
- Probability of Progress: X/5 (weighted X.X)

Why Pursue:

- [Key strength 1]
- [Key strength 2]
- [Key strength 3]

Friction Points:

- [Friction 1]
- [Friction 2]

Link: [URL]

-----

## ROLES ALREADY SCORED (Previously Evaluated)

### [Company Name] - [Role Title]

EXISTING SCORE: X/25 | [Status: Applied/Not Applied]
Location: [Location] | Compensation: [Compensation]
Link: [URL]

-----

## CURRENT TOP 5 TO PURSUE (All Sources Combined)

1. [Company] - [Role] (X/25) - [Status]
1. [Company] - [Role] (X/25) - [Status]
1. [Company] - [Role] (X/25) - [Status]
1. [Company] - [Role] (X/25) - [Status]
1. [Company] - [Role] (X/25) - [Status]

-----

## ROLES FILTERED OUT

Below $180K Threshold: X roles
Technical Platform Ownership: X roles
Sales/BD Focus: X roles
Domain Mismatch: X roles
Clearance Required: X roles
Below 20 Score: X roles

-----

IMMEDIATE ACTION ITEMS:

This Week:

- [Highest priority unapplied role]
- [Second priority unapplied role]

Next Week:

- [Third priority unapplied role]

## Quality Checks Before Finalizing

- Searched past conversations for ALL roles before scoring
- Used existing scores where found (no re-evaluation)
- Applied gate checks for technical platform ownership
- Scored each category independently (0-5 scale)
- Applied correct weightings (40%, 15%, 15%, 15%, 15%)
- Verified compensation meets $180K+ threshold
- Checked for clearance requirements
- Identified friction points honestly
- Provided direct links to all roles
- Updated application status for known applied roles

## Critical Reminders

ABSOLUTE RULE - NEVER VIOLATE:
Before scoring ANY role, Claude MUST:

1. Call conversation_search with company name + role title
1. If score exists then use that exact score
1. If no score exists then apply locked framework
1. NEVER re-score a previously evaluated role

Scoring Consistency:

- Same role = same score across all conversations
- No drift, no reinterpretation, no adjustments
- Framework is locked and never changes

Compensation Override:

- Roles paying $225K+ total comp can override technical stretch
- Still cap at 14/25 for technical platform ownership

Product Manager Roles:

- Acceptable when emphasizing delivery coordination
- Score low when core focus is product vision/strategy
- No automatic disqualification based on title alone

## Integration Notes

This skill should be triggered by user saying:

- "Run Indeed Job Prompt"
- "Run combined job search"
- "Search for new roles"
- "Run daily job search"

When triggered, execute full workflow across ALL 10 keywords on both Indeed and Dice, then consolidate and present results.

## Remember

- Consistency over everything - Same role must score identically every time
- Search first, score second - Never skip the conversation_search step
- Honesty about friction - Call out real gaps and challenges
- Links are critical - Every role needs a clickable application link
- Application tracking matters - Update status for known applied/rejected roles
