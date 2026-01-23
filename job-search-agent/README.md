# Job Search Agent

A 3-layer architecture agent for automated job searching, scoring, and classification.

## Purpose

Automate daily job searches across Indeed and Dice (with stubs for LinkedIn, Glassdoor, ZipRecruiter) for senior program management roles. Apply consistent weighted scoring to avoid "scoring drift" across conversations.

## Architecture

### Layer 1: Directives (What to do)
Markdown SOPs that define goals, inputs, tools, outputs, and edge cases:
- `directives/daily_job_search.md` - Main search workflow
- `directives/score_role.md` - Scoring framework (0-25 scale, weighted)
- `directives/classify_role.md` - Classification thresholds and auto-skip rules

### Layer 2: Orchestration (Decision making)
Claude Code reads directives, makes intelligent routing decisions, calls execution scripts in the right order, handles errors, and generates final reports.

See: `ORCHESTRATION.md`

### Layer 3: Execution (Doing the work)
Python scripts that handle deterministic operations:
- Job searches via MCP connectors
- Deduplication and filtering
- Score calculation
- Output formatting

## Target Roles

- Senior Program Manager
- Principal Program Manager
- Director Program Management
- Portfolio Manager
- Product Manager (delivery-focused)
- Transformation Lead

**Compensation:** $180K+ (minimum)
**Location:** Remote US or Hybrid Houston, TX

## Scoring Framework

5 weighted categories (0-5 scale each):
1. **Leadership Alignment** (40%) - Cross-functional delivery leadership
2. **Domain Overlap** (15%) - SaaS, modernization, enterprise systems
3. **Technical Depth Match** (15%) - Delivery coordination vs. platform ownership
4. **Culture/Org Fit** (15%) - Company maturity and structure alignment
5. **Probability of Progress** (15%) - Background match and hiring likelihood

**Total Score:** 0-25 scale
- 22-25: Pursue Aggressively
- 18-22: Selective Apply (Low Expectation)
- <18: Skip

**Critical Rule:** Always check past conversations before scoring. Same role = same score every time.

## Usage

In Claude Code, say:
```
Run daily job search
```

Claude will:
1. Search 10 keywords across Indeed and Dice
2. Deduplicate and filter by $180K+ compensation
3. Check past scores for each role
4. Score new roles using the framework
5. Generate markdown report with pursue/skip recommendations

## Technical Platform Ownership Gate

Roles with 2+ of these characteristics are capped at 14/25 and auto-skipped:
1. Managing IT engineers directly
2. Final authority on platform configuration
3. Platform reliability/uptime accountability
4. Day-one technical platform expertise required
5. Hands-on technical implementation ownership

## Auto-Skip Criteria

Regardless of score, skip if:
- Sales/business development focus
- HR operations/people enablement
- Deep technical implementation
- Security clearance required
- Required certification not held

## Files Overview

**Directives:**
- Daily search SOP with 10 target keywords
- Locked scoring framework (never changes)
- Classification rules and thresholds

**Execution Scripts:**
- `search_indeed.py` - Indeed MCP connector wrapper
- `search_dice.py` - Dice MCP connector wrapper
- `search_*.py` (3 stubs) - Future connector placeholders
- `deduplicate_results.py` - Consolidate and filter
- `check_past_scores.py` - conversation_search wrapper
- `gate_check.py` - Technical platform ownership detector
- `calculate_score.py` - Weighted scoring math
- `classify_role.py` - Apply thresholds and auto-skip
- `format_output.py` - Generate markdown report

## Setup

No setup required beyond having Claude Code with Indeed and Dice MCP connectors enabled.

## Extending

To add new job boards:
1. Create `execution/search_[source].py` following the pattern
2. Update `directives/daily_job_search.md` to include new source
3. Claude Code will automatically integrate it into the workflow
