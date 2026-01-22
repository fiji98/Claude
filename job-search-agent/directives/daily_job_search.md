# Daily Job Search Directive

## Purpose
Define the strategy and parameters for automated daily job searches across multiple platforms.

## Search Parameters

### Target Roles
- Software Engineer
- Senior Software Engineer
- Full Stack Developer
- Backend Engineer
- Frontend Engineer

### Keywords to Include
- Python
- JavaScript / TypeScript
- React
- Node.js
- AWS / Cloud
- Microservices
- API Development

### Keywords to Exclude
- Intern
- Junior (unless explicitly Senior)
- Unpaid
- Contract (if seeking full-time)
- On-site only (if seeking remote)

## Search Locations

### Primary Locations
- Remote (US)
- San Francisco, CA
- New York, NY
- Austin, TX
- Seattle, WA

### Location Preferences
1. Fully remote preferred
2. Hybrid acceptable if in primary location
3. Relocation assistance required for non-primary locations

## Job Sources

### Platforms to Search
1. **LinkedIn**
   - Use "Easy Apply" filter
   - Posted within last 24 hours

2. **Indeed**
   - Filter by date posted: Last 24 hours
   - Filter by company ratings: 3.5+ stars

3. **AngelList/Wellfound**
   - Focus on Series A-C startups
   - Equity compensation visible

4. **Company Career Pages** (Direct)
   - List of target companies to check daily
   - Often have exclusive postings

### Search Frequency
- Execute: Once per day
- Optimal time: 6:00 AM (catches postings from previous day)
- Backup run: 6:00 PM (catches same-day postings)

## Filtering Rules

### Must Have
- Clear job description
- Salary range posted OR company transparent about compensation
- Technology stack listed
- Job posted within last 48 hours

### Nice to Have
- Benefits information
- Company culture description
- Team size information
- Growth opportunities mentioned

### Auto-Reject Criteria
- Job description is generic/template
- No technology stack mentioned
- "Rockstar" or "Ninja" in title (unless company culture assessment overrides)
- Excessive qualifications (10+ years for non-senior roles)
- Red flags in company reviews

## Data Collection

### Required Fields to Extract
- Job title
- Company name
- Location
- Salary range (if available)
- Job description
- Required skills
- Preferred skills
- Application deadline (if stated)
- Job posting date
- Job URL

### Metadata to Track
- Source platform
- Date discovered
- Search query that found it
- Company size (if available)
- Company funding stage (for startups)

## Output Format

### Daily Report Structure
```
Date: YYYY-MM-DD
Total Jobs Found: X
New Jobs (not seen before): Y

High Priority Jobs (score > 8.0): [count]
Medium Priority Jobs (score 6.0-8.0): [count]
Low Priority Jobs (score < 6.0): [count]

Top 10 Jobs:
1. [Job Title] at [Company] - Score: X.X
   - Location: ...
   - Key Match: ...
   - Apply Link: ...

2. [...]
```

## Success Metrics

### Quantity Metrics
- Target: 10-30 new relevant jobs per day
- If < 5: Expand search criteria
- If > 50: Tighten filters

### Quality Metrics
- At least 5 jobs with score > 7.0
- At least 2 jobs from target companies
- Less than 20% false positives (irrelevant jobs)

## Schedule

### Daily Execution
- Morning run: 6:00 AM local time
- Evening run: 6:00 PM local time (optional)

### Weekly Review
- Sunday: Review and update search criteria
- Analyze metrics from past week
- Adjust keywords based on results

## Notes

- Keep search criteria updated based on career goals
- Adjust as you gain interviews/offers
- Monitor for new job platforms emerging
- Consider seasonal trends (hiring freezes, etc.)
