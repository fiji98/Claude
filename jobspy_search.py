#!/usr/bin/env python3
"""
JOBSPY JOB SEARCH AUTOMATION
============================
Version: 1.0
Date: January 26, 2026
Author: Built for Cody Moore's job search

PURPOSE:
Scrapes job postings from LinkedIn, Indeed, Glassdoor, Google Jobs, and ZipRecruiter
using keywords from Cody's Scoring Framework. Outputs structured CSV ready for
scoring in Claude.

SETUP (Claude Code):
1. Run: pip install python-jobspy pandas
2. Run: python jobspy_search.py
3. Output: jobs_YYYYMMDD_HHMMSS.csv

OPTIONAL PROXY SETUP:
If you get rate limited (429 errors), add proxies:
- Free rotating proxies: https://free-proxy-list.net/
- Or use a proxy service like Bright Data, Oxylabs, etc.

RATE LIMITING NOTES:
- Indeed: Best scraper, rarely rate limits
- LinkedIn: Most restrictive, limits around page 10 without proxies
- Glassdoor: Moderate
- Google Jobs: Requires specific search syntax
- ZipRecruiter: Moderate

CUSTOMIZATION:
- Edit SEARCH_KEYWORDS to add/remove job titles
- Edit LOCATIONS to change geographic focus
- Edit FILTERS to adjust hard filters
- Edit HOURS_OLD to change recency window
"""

import csv
import os
from datetime import datetime
from typing import Optional

try:
    from jobspy import scrape_jobs
    import pandas as pd
except ImportError:
    print("ERROR: Required packages not installed.")
    print("Run: pip install python-jobspy pandas")
    exit(1)


# =============================================================================
# CONFIGURATION - EDIT THESE TO CUSTOMIZE YOUR SEARCH
# =============================================================================

# Primary Keywords (Program/Portfolio Management) - High priority
PRIMARY_KEYWORDS = [
    "Senior Program Manager",
    "Principal Program Manager",
    "Director Program Management",
    "Portfolio Manager",
    "Portfolio Manager IT",
    "Technology Program Manager",
    "Business Program Manager",
    "Transformation Lead",
    "Delivery Lead",
    "Program Director",
]

# Secondary Keywords (Operations/Service Delivery)
SECONDARY_KEYWORDS = [
    "Director of Operations",
    "Director of Service Delivery",
    "Director of Customer Support",
    "Customer Success Operations Manager",
    "IT Service Management Director",
    "Operations Program Manager",
    "Business Operations Director",
    "Service Delivery Manager",
    "Director of Support Operations",
    "Customer Operations Manager",
    "Director of Client Success Operations",
    "Senior Director of Support",
    "Head of Service Delivery",
]

# Tertiary Keywords (Evaluate Carefully)
TERTIARY_KEYWORDS = [
    "VP of Operations",
    "VP of Customer Success",
    "Chief of Staff",
    "Head of Delivery",
    "Director of Strategic Operations",
]

# Combine all keywords (or comment out tiers you want to skip)
SEARCH_KEYWORDS = PRIMARY_KEYWORDS + SECONDARY_KEYWORDS + TERTIARY_KEYWORDS

# Locations to search
LOCATIONS = [
    {"location": "Houston, TX", "is_remote": False},
    {"location": "United States", "is_remote": True},  # Remote US
]

# Job boards to scrape
# Options: "linkedin", "indeed", "glassdoor", "google", "zip_recruiter"
# Note: LinkedIn is most restrictive, Indeed is most reliable
JOB_SITES = ["indeed", "linkedin", "zip_recruiter", "glassdoor"]

# Filters
HOURS_OLD = 72  # Only jobs posted in last 72 hours (3 days)
RESULTS_PER_KEYWORD = 25  # Results per keyword per site
JOB_TYPE = "fulltime"  # fulltime, parttime, internship, contract
COUNTRY = "USA"

# Auto-skip patterns (from Scoring Framework)
# Jobs containing these phrases will be flagged
SKIP_PATTERNS = [
    # Sales/Business Development
    "rainmaker", "revenue generation", "book of business", "quota",
    "sales targets", "cold calling", "business development",
    # HR/People Operations
    "people operations", "HR generalist", "total rewards",
    "benefits administration", "HRIS",
    # Deep Technical
    "hands-on coding", "write production code", "architect systems",
    "platform engineering", "design AI/ML systems", "software engineer",
    # Consulting (Billable)
    "billable utilization", "client billable work", "consulting engagement",
    # Industry Requirements
    "security clearance required", "CPA required", "CPA certification",
]

# Proxy configuration (uncomment and add proxies if rate limited)
# PROXIES = [
#     "user:pass@host:port",
#     "user:pass@host:port",
# ]
PROXIES = None

# Output configuration
OUTPUT_DIR = "."  # Current directory, or specify a path
DESCRIPTION_FORMAT = "markdown"  # "markdown" or "html"


# =============================================================================
# MAIN SCRAPING LOGIC - DON'T EDIT BELOW UNLESS YOU KNOW WHAT YOU'RE DOING
# =============================================================================

def check_skip_patterns(text: str) -> Optional[str]:
    """Check if job text contains any skip patterns. Returns matching pattern or None."""
    if not text:
        return None
    text_lower = text.lower()
    for pattern in SKIP_PATTERNS:
        if pattern.lower() in text_lower:
            return pattern
    return None


def run_search(keyword: str, location: str, is_remote: bool) -> pd.DataFrame:
    """Run a single search and return results as DataFrame."""
    try:
        print(f"  Searching: '{keyword}' in {location} (remote={is_remote})...")
        
        jobs = scrape_jobs(
            site_name=JOB_SITES,
            search_term=keyword,
            location=location,
            is_remote=is_remote,
            results_wanted=RESULTS_PER_KEYWORD,
            hours_old=HOURS_OLD,
            job_type=JOB_TYPE,
            country_indeed=COUNTRY,
            description_format=DESCRIPTION_FORMAT,
            proxies=PROXIES,
            # linkedin_fetch_description=True,  # Slower but gets full descriptions
        )
        
        if jobs is not None and len(jobs) > 0:
            jobs['search_keyword'] = keyword
            jobs['search_location'] = location
            jobs['search_remote'] = is_remote
            print(f"    Found {len(jobs)} jobs")
            return jobs
        else:
            print(f"    No results")
            return pd.DataFrame()
            
    except Exception as e:
        print(f"    ERROR: {str(e)}")
        return pd.DataFrame()


def deduplicate_jobs(df: pd.DataFrame) -> pd.DataFrame:
    """Remove duplicate jobs based on company + title + location."""
    if df.empty:
        return df
    
    # Create a dedup key
    df['dedup_key'] = (
        df['company'].fillna('').str.lower().str.strip() + '|' +
        df['title'].fillna('').str.lower().str.strip() + '|' +
        df['location'].fillna('').str.lower().str.strip()
    )
    
    # Keep first occurrence (preserves the keyword that found it first)
    df_deduped = df.drop_duplicates(subset='dedup_key', keep='first')
    df_deduped = df_deduped.drop(columns=['dedup_key'])
    
    return df_deduped


def flag_skip_candidates(df: pd.DataFrame) -> pd.DataFrame:
    """Flag jobs that match skip patterns."""
    if df.empty:
        return df
    
    def check_job(row):
        # Check title and description
        text = f"{row.get('title', '')} {row.get('description', '')}"
        return check_skip_patterns(text)
    
    df['skip_flag'] = df.apply(check_job, axis=1)
    return df


def calculate_keyword_tier(keyword: str) -> str:
    """Return the tier (Primary/Secondary/Tertiary) for a keyword."""
    if keyword in PRIMARY_KEYWORDS:
        return "Primary"
    elif keyword in SECONDARY_KEYWORDS:
        return "Secondary"
    elif keyword in TERTIARY_KEYWORDS:
        return "Tertiary"
    return "Unknown"


def format_output(df: pd.DataFrame) -> pd.DataFrame:
    """Format the output DataFrame with columns needed for scoring."""
    if df.empty:
        return df
    
    # Add tier based on search keyword
    df['keyword_tier'] = df['search_keyword'].apply(calculate_keyword_tier)
    
    # Select and rename columns for output
    output_columns = [
        'site',           # Source (indeed, linkedin, etc.)
        'title',          # Job title
        'company',        # Company name
        'location',       # Job location
        'job_type',       # fulltime, etc.
        'interval',       # yearly, hourly, etc.
        'min_amount',     # Salary min
        'max_amount',     # Salary max
        'job_url',        # Link to apply
        'description',    # Full job description
        'date_posted',    # When posted
        'search_keyword', # What keyword found this
        'keyword_tier',   # Primary/Secondary/Tertiary
        'search_remote',  # Was this a remote search
        'skip_flag',      # Flagged for potential skip (or None)
    ]
    
    # Only include columns that exist
    available_columns = [col for col in output_columns if col in df.columns]
    df_output = df[available_columns].copy()
    
    # Sort by tier (Primary first), then by salary (highest first)
    tier_order = {'Primary': 0, 'Secondary': 1, 'Tertiary': 2, 'Unknown': 3}
    df_output['tier_sort'] = df_output['keyword_tier'].map(tier_order)
    df_output['salary_sort'] = df_output['max_amount'].fillna(0)
    df_output = df_output.sort_values(
        by=['tier_sort', 'salary_sort'],
        ascending=[True, False]
    )
    df_output = df_output.drop(columns=['tier_sort', 'salary_sort'])
    
    return df_output


def main():
    """Main execution function."""
    print("=" * 60)
    print("JOBSPY JOB SEARCH")
    print(f"Started: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print("=" * 60)
    print(f"\nKeywords: {len(SEARCH_KEYWORDS)}")
    print(f"Locations: {len(LOCATIONS)}")
    print(f"Sites: {', '.join(JOB_SITES)}")
    print(f"Hours old: {HOURS_OLD}")
    print(f"Results per keyword: {RESULTS_PER_KEYWORD}")
    print("\n" + "-" * 60)
    
    all_jobs = []
    total_searches = len(SEARCH_KEYWORDS) * len(LOCATIONS)
    search_count = 0
    
    for keyword in SEARCH_KEYWORDS:
        for loc_config in LOCATIONS:
            search_count += 1
            print(f"\n[{search_count}/{total_searches}]")
            
            jobs = run_search(
                keyword=keyword,
                location=loc_config["location"],
                is_remote=loc_config["is_remote"]
            )
            
            if not jobs.empty:
                all_jobs.append(jobs)
    
    print("\n" + "-" * 60)
    print("PROCESSING RESULTS...")
    
    if not all_jobs:
        print("No jobs found. Check your search parameters or try again later.")
        return
    
    # Combine all results
    df_combined = pd.concat(all_jobs, ignore_index=True)
    print(f"Total jobs before dedup: {len(df_combined)}")
    
    # Deduplicate
    df_deduped = deduplicate_jobs(df_combined)
    print(f"Total jobs after dedup: {len(df_deduped)}")
    
    # Flag skip candidates
    df_flagged = flag_skip_candidates(df_deduped)
    skip_count = df_flagged['skip_flag'].notna().sum()
    print(f"Jobs flagged for potential skip: {skip_count}")
    
    # Format output
    df_output = format_output(df_flagged)
    
    # Generate output filename
    timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
    output_file = os.path.join(OUTPUT_DIR, f"jobs_{timestamp}.csv")
    
    # Save to CSV
    df_output.to_csv(output_file, index=False, quoting=csv.QUOTE_NONNUMERIC)
    print(f"\nOutput saved to: {output_file}")
    
    # Summary statistics
    print("\n" + "=" * 60)
    print("SUMMARY")
    print("=" * 60)
    print(f"Total unique jobs: {len(df_output)}")
    print(f"\nBy Tier:")
    print(df_output['keyword_tier'].value_counts().to_string())
    print(f"\nBy Source:")
    print(df_output['site'].value_counts().to_string())
    print(f"\nJobs with salary data: {df_output['max_amount'].notna().sum()}")
    print(f"Jobs flagged for skip review: {skip_count}")
    
    # Show salary range if available
    if df_output['max_amount'].notna().any():
        avg_max = df_output['max_amount'].mean()
        print(f"Average max salary (where listed): ${avg_max:,.0f}")
    
    print("\n" + "=" * 60)
    print(f"Completed: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print("=" * 60)
    print(f"\nNext step: Upload {output_file} to Claude for scoring.")


if __name__ == "__main__":
    main()
