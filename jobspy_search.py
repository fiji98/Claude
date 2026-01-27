#!/usr/bin/env python3
"""
JobSpy Job Search Script
Uses python-jobspy to search multiple job boards simultaneously.
"""

import json
import sys
from jobspy import scrape_jobs
import pandas as pd


def search_jobs(
    search_term: str = "Program Manager",
    location: str = "Remote",
    results_wanted: int = 25,
    hours_old: int = 72,
    country: str = "USA",
    sites: list = None
) -> pd.DataFrame:
    """
    Search multiple job boards using JobSpy.

    Args:
        search_term: Job title or keywords to search
        location: Job location
        results_wanted: Number of results per site
        hours_old: Only show jobs posted within this many hours
        country: Country for job search
        sites: List of sites to search (default: all)

    Returns:
        DataFrame with job listings
    """
    if sites is None:
        sites = ["indeed", "linkedin", "glassdoor", "zip_recruiter"]

    print(f"Searching for: {search_term}", file=sys.stderr)
    print(f"Location: {location}", file=sys.stderr)
    print(f"Sites: {', '.join(sites)}", file=sys.stderr)
    print(f"Results wanted: {results_wanted} per site", file=sys.stderr)
    print(f"Hours old: {hours_old}", file=sys.stderr)
    print("-" * 50, file=sys.stderr)

    all_jobs = []

    # Try each site individually to handle failures gracefully
    for site in sites:
        try:
            print(f"Searching {site}...", file=sys.stderr)
            jobs = scrape_jobs(
                site_name=[site],
                search_term=search_term,
                location=location,
                results_wanted=results_wanted,
                hours_old=hours_old,
                country_indeed=country,
            )
            if len(jobs) > 0:
                all_jobs.append(jobs)
                print(f"  Found {len(jobs)} jobs from {site}", file=sys.stderr)
            else:
                print(f"  No jobs found from {site}", file=sys.stderr)
        except Exception as e:
            print(f"  Error searching {site}: {e}", file=sys.stderr)

    if all_jobs:
        return pd.concat(all_jobs, ignore_index=True)
    return pd.DataFrame()


def main():
    """
    CLI interface for JobSpy search.

    Usage:
        python jobspy_search.py [search_term] [location] [results_wanted] [hours_old]

    Examples:
        python jobspy_search.py
        python jobspy_search.py "Senior Program Manager"
        python jobspy_search.py "Program Manager" "San Francisco, CA" 50
    """
    # Default values
    search_term = "Program Manager"
    location = "Remote"
    results_wanted = 25
    hours_old = 72

    # Parse command line arguments
    if len(sys.argv) > 1:
        search_term = sys.argv[1]
    if len(sys.argv) > 2:
        location = sys.argv[2]
    if len(sys.argv) > 3:
        results_wanted = int(sys.argv[3])
    if len(sys.argv) > 4:
        hours_old = int(sys.argv[4])

    # Run search
    jobs_df = search_jobs(
        search_term=search_term,
        location=location,
        results_wanted=results_wanted,
        hours_old=hours_old
    )

    # Display results
    if len(jobs_df) > 0:
        print(f"\nFound {len(jobs_df)} jobs:\n", file=sys.stderr)

        # Save to CSV
        output_file = "jobs_output.csv"
        jobs_df.to_csv(output_file, index=False)
        print(f"Results saved to: {output_file}", file=sys.stderr)

        # Print summary to stdout as JSON
        summary_cols = ["title", "company", "location", "job_url", "site"]
        available_cols = [c for c in summary_cols if c in jobs_df.columns]
        summary = jobs_df[available_cols].to_dict(orient="records")
        print(json.dumps(summary, indent=2, default=str))
    else:
        print("No jobs found.", file=sys.stderr)
        print("[]")


if __name__ == "__main__":
    main()
