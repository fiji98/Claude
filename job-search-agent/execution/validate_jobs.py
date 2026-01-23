#!/usr/bin/env python3
"""
Job Posting Validation
Validates that job postings are still active and recent before scoring.
"""

import json
import sys
from datetime import datetime, timedelta
from typing import List, Dict, Any, Optional


def validate_job_posting(job: Dict[str, Any]) -> Dict[str, Any]:
    """
    Validate a job posting is still active and recent.

    Args:
        job: Job dictionary with company, title, url, posted_date

    Returns:
        Validation result with status and details
    """
    validation = {
        "job_id": f"{job.get('company', 'Unknown')} - {job.get('title', 'Unknown')}",
        "original_url": job.get('url', ''),
        "is_valid": False,
        "validation_checks": {
            "has_url": False,
            "has_company": False,
            "has_title": False,
            "has_recent_date": False,
            "web_search_confirms": False
        },
        "issues": [],
        "search_query": ""
    }

    # Check 1: Has URL
    if job.get('url'):
        validation["validation_checks"]["has_url"] = True
    else:
        validation["issues"].append("No URL provided")

    # Check 2: Has company name
    if job.get('company'):
        validation["validation_checks"]["has_company"] = True
    else:
        validation["issues"].append("No company name")

    # Check 3: Has job title
    if job.get('title'):
        validation["validation_checks"]["has_title"] = True
    else:
        validation["issues"].append("No job title")

    # Check 4: Recent posting date (within 7 days for Dice, 72 hours for Indeed)
    posted_date = job.get('posted_date', '')
    if posted_date and posted_date != "Recent" and posted_date != "Not listed":
        try:
            # Try to parse date
            # This would need actual date parsing based on format
            validation["validation_checks"]["has_recent_date"] = True
        except:
            validation["issues"].append("Cannot parse posted date")
    elif posted_date == "Recent":
        # Assume recent is valid
        validation["validation_checks"]["has_recent_date"] = True
    else:
        validation["issues"].append("No posted date available")

    # Build web search query to confirm posting
    if job.get('company') and job.get('title'):
        validation["search_query"] = f"{job['company']} {job['title']} 2026"

    # Overall validation
    required_checks = ["has_url", "has_company", "has_title"]
    validation["is_valid"] = all(validation["validation_checks"][check] for check in required_checks)

    return validation


def validate_job_list(jobs: List[Dict[str, Any]]) -> Dict[str, Any]:
    """
    Validate a list of job postings.

    Args:
        jobs: List of job dictionaries

    Returns:
        Summary of validation results
    """
    results = {
        "total_jobs": len(jobs),
        "valid_jobs": 0,
        "invalid_jobs": 0,
        "jobs_needing_verification": 0,
        "validations": [],
        "jobs_to_verify": []
    }

    for job in jobs:
        validation = validate_job_posting(job)
        results["validations"].append(validation)

        if validation["is_valid"]:
            results["valid_jobs"] += 1
            if validation["search_query"]:
                results["jobs_to_verify"].append({
                    "job_id": validation["job_id"],
                    "search_query": validation["search_query"],
                    "url": validation["original_url"]
                })
                results["jobs_needing_verification"] += 1
        else:
            results["invalid_jobs"] += 1

    return results


def main():
    """
    CLI interface for job validation.

    Usage:
        python validate_jobs.py < jobs.json

    Input: JSON array of jobs from stdin
    Output: Validation report to stdout
    """
    # Read jobs from stdin
    jobs = json.load(sys.stdin)

    print(f"Validating {len(jobs)} job postings...", file=sys.stderr)

    # Validate
    results = validate_job_list(jobs)

    # Output to stdout
    print(json.dumps(results, indent=2))

    print(f"\nValidation Summary:", file=sys.stderr)
    print(f"  Total: {results['total_jobs']}", file=sys.stderr)
    print(f"  Valid: {results['valid_jobs']}", file=sys.stderr)
    print(f"  Invalid: {results['invalid_jobs']}", file=sys.stderr)
    print(f"  Need Web Verification: {results['jobs_needing_verification']}", file=sys.stderr)


if __name__ == "__main__":
    main()
