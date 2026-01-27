# JobSpy Job Search Automation

## Quick Start (Claude Code)

### Step 1: Install Dependencies
```bash
pip install python-jobspy pandas
```

### Step 2: Run the Script
```bash
python jobspy_search.py
```

### Step 3: Get Your Results
The script outputs a CSV file named `jobs_YYYYMMDD_HHMMSS.csv` with all found jobs.

---

## What It Does

1. **Searches 5 job boards simultaneously:**
   - Indeed (most reliable)
   - LinkedIn (rate limits quickly without proxies)
   - Glassdoor
   - ZipRecruiter
   - Google Jobs (optional)

2. **Uses your exact keywords from Scoring Framework:**
   - Primary: Senior Program Manager, Director Program Management, etc.
   - Secondary: Director of Operations, Director of Service Delivery, etc.
   - Tertiary: VP of Operations, Chief of Staff, etc.

3. **Searches your target locations:**
   - Houston, TX (hybrid)
   - Remote US

4. **Pre-filters results:**
   - Full-time only
   - Posted in last 72 hours
   - Flags jobs matching skip patterns (sales, HR, deep tech, etc.)

5. **Outputs structured CSV ready for scoring:**
   - Source, Title, Company, Location, Salary, URL, Description
   - Keyword tier (Primary/Secondary/Tertiary)
   - Skip flags for review

---

## Configuration Options

Edit the top of `jobspy_search.py` to customize:

### Keywords
```python
PRIMARY_KEYWORDS = [...]      # High priority searches
SECONDARY_KEYWORDS = [...]    # Medium priority
TERTIARY_KEYWORDS = [...]     # Lower priority, evaluate carefully
```

### Locations
```python
LOCATIONS = [
    {"location": "Houston, TX", "is_remote": False},
    {"location": "United States", "is_remote": True},
]
```

### Recency
```python
HOURS_OLD = 72  # Jobs posted in last X hours
```

### Job Boards
```python
JOB_SITES = ["indeed", "linkedin", "zip_recruiter", "glassdoor"]
```

---

## Handling Rate Limits

If you get 429 errors (rate limited), you have options:

### Option 1: Remove LinkedIn
LinkedIn is the most aggressive. Edit `JOB_SITES` to remove it:
```python
JOB_SITES = ["indeed", "zip_recruiter", "glassdoor"]
```

### Option 2: Add Proxies
Uncomment and configure the PROXIES variable:
```python
PROXIES = [
    "user:pass@host:port",
    "user:pass@host:port",
]
```

Free proxy sources (less reliable):
- https://free-proxy-list.net/
- https://www.proxyscrape.com/free-proxy-list

Paid proxy services (more reliable):
- Bright Data
- Oxylabs
- Smartproxy

### Option 3: Run Less Frequently
Wait a few hours between runs. Indeed rarely rate limits, so you can run that more often.

---

## Output Format

The CSV contains these columns:

| Column | Description |
|--------|-------------|
| site | Source (indeed, linkedin, etc.) |
| title | Job title |
| company | Company name |
| location | Job location |
| job_type | fulltime, etc. |
| interval | yearly, hourly, etc. |
| min_amount | Salary minimum (if listed) |
| max_amount | Salary maximum (if listed) |
| job_url | Link to apply |
| description | Full job description |
| date_posted | When posted |
| search_keyword | What keyword found this job |
| keyword_tier | Primary/Secondary/Tertiary |
| search_remote | Was this a remote search |
| skip_flag | Pattern that triggered skip flag (or empty) |

---

## Workflow Integration

### Option A: Manual (Simple)
1. Run script in Claude Code
2. Download the CSV
3. Upload to Claude chat with: "Score these jobs using my framework"

### Option B: Scheduled (Advanced)
Set up a cron job or GitHub Action to run daily:

```bash
# Run daily at 7am
0 7 * * * cd /path/to/script && python jobspy_search.py
```

### Option C: Email Results
Add this to the end of the script to email yourself:
```python
import smtplib
from email.mime.multipart import MIMEMultipart
from email.mime.base import MIMEBase
from email import encoders

# Add email sending code here
```

---

## Troubleshooting

### "No results found"
- Try broader keywords
- Increase HOURS_OLD to 168 (7 days)
- Check if sites are blocking (try one site at a time)

### "Response code 429"
- Rate limited. Wait an hour or add proxies.
- Remove LinkedIn from JOB_SITES (it's most aggressive)

### "Import error"
- Run: `pip install python-jobspy pandas`

### "SSL error"
- Try: `pip install --upgrade certifi`

---

## Notes

- **Indeed is the MVP:** It rarely rate limits and has the most listings
- **LinkedIn is picky:** Works great with proxies, frustrating without
- **Glassdoor is okay:** Moderate reliability
- **Google Jobs requires exact syntax:** Use the google_search_term parameter with specific format

---

## Next Steps After Running

1. Review the CSV for obvious mismatches
2. Upload to Claude with: "Score these jobs against my Scoring Framework"
3. Focus on 20+ scores first
4. Run Company Research on promising matches
5. Tailor resume for top picks

---

## Version History

- **v1.0** (Jan 26, 2026): Initial release with all keywords from Scoring Framework
