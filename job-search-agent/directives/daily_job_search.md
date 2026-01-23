# Daily Job Search - Standard Operating Procedure

## Objective
Execute comprehensive job searches across all available connectors, apply consistent scoring, maintain zero scoring drift across conversations.

## Target Parameters

### Compensation
- **Minimum:** $180,000+ total compensation (base + bonus)
- **Override:** Roles paying $225,000+ can override technical stretch concerns

### Location
- Remote US (primary)
- Hybrid Houston, TX (secondary)

### Job Type
- Full-time only

### Posting Recency
- **Indeed:** Last 72 hours when available
- **Dice:** Last 7 days (closest available filter)
- **LinkedIn:** Last 7 days (when connector available)
- **Glassdoor:** Last 7 days (when connector available)
- **ZipRecruiter:** Last 7 days (when connector available)

## Target Keywords (Search ALL)

Execute searches for each of these keywords across all available connectors:

1. Senior Program Manager
2. Principal Program Manager
3. Director Program Management
4. Portfolio Manager
5. Portfolio Manager IT
6. Product Manager
7. Senior Product Manager
8. Business Program Manager
9. Operations Manager
10. Transformation Lead

## Execution Workflow

### Step 1: Execute Searches

For each keyword in target list:
- Run search on Indeed
- Run search on Dice
- Run search on LinkedIn when available
- Run search on Glassdoor when available
- Run search on ZipRecruiter when available

### Step 2: Consolidate Results

Combine all results from all sources:
- Remove duplicate companies/roles (same company + similar title = duplicate)
- Filter out roles below $180,000 threshold
- Sort by posting date (newest first)

### Step 3: Score Each Role

For EVERY role, follow this process:

**3a. Check Past Scores FIRST (CRITICAL - DO NOT SKIP)**

Use conversation_search with company name + role title

**IF SCORE EXISTS:**
- Use that exact score
- Skip to classification
- Mark as previously_scored: true

**IF NO SCORE EXISTS:**
- Proceed to 3b

**3b. Gate Check - Technical Platform Ownership**

Check if role meets 2+ of these criteria:
1. Managing IT engineers directly?
2. Final authority on platform configuration/architecture?
3. Platform reliability/uptime accountability?
4. Day-one technical platform expertise required?
5. Hands-on technical implementation ownership?

**IF 2+ YES (Platform Ownership):**
- Cap total score at 14/25
- Mark as auto-skip
- Skip to classification

**IF 0-1 YES:**
- Proceed to 3c

**3c. Calculate Score**

Apply scoring framework from `score_role.md`:
- Score each category 0-5
- Apply weights (40%, 15%, 15%, 15%, 15%)
- Generate total score (0-25 scale)
- Provide reasoning for each category

### Step 4: Classify Roles

Apply classification from `classify_role.md`:
- **22-25:** Pursue Aggressively
- **18-22:** Selective Apply (Low Expectation)
- **Below 18:** Skip

Check auto-skip criteria even for roles scoring 18+

### Step 5: Generate Output

Create final report with:
- NEW High-Priority Roles (20+) with full details
- Roles Already Scored (from past conversations)
- Current Top 5 to Pursue (all sources combined)
- Roles Filtered Out (with counts and reasons)
- Immediate Action Items (this week and next week)

## Success Criteria

- All 10 keywords searched across all available connectors
- Zero scoring drift (same role = same score every time)
- Clear pursuit recommendations
- Direct application links for all roles
- Honest friction point assessment

## Edge Cases

- **No new roles found:** Report this clearly, don't force low-quality results
- **Connector timeout/error:** Continue with available connectors, note which failed
- **Duplicate roles across sources:** Keep the one with most detail, note all sources
- **Scoring conflicts:** Past score always wins, never re-score
- **Ambiguous compensation:** If can't determine from multiple fields, note as "Not listed"
- **Borderline platform ownership:** When unsure, ask user or proceed with caution
