#!/usr/bin/env python3
"""
Deduplicate and Filter Job Results
Consolidates job listings from multiple sources and removes duplicates.
"""

import json
import sys
import re
from typing import List, Dict, Any
from difflib import SequenceMatcher


def normalize_company_name(company: str) -> str:
    """
    Normalize company name for comparison.

    Args:
        company: Raw company name

    Returns:
        Normalized company name (lowercase, no special chars)
    """
    # Remove common suffixes
    company = re.sub(r'\s+(Inc\.?|LLC|Ltd\.?|Corp\.?|Corporation|Company)$', '', company, flags=re.IGNORECASE)
    # Remove special characters
    company = re.sub(r'[^\w\s]', '', company)
    # Lowercase and strip
    return company.lower().strip()


def normalize_title(title: str) -> str:
    """
    Normalize job title for comparison.

    Args:
        title: Raw job title

    Returns:
        Normalized title (lowercase, standardized)
    """
    # Standardize common abbreviations
    title = re.sub(r'\bSr\.?\b', 'Senior', title, flags=re.IGNORECASE)
    title = re.sub(r'\bJr\.?\b', 'Junior', title, flags=re.IGNORECASE)
    title = re.sub(r'\bPM\b', 'Program Manager', title, flags=re.IGNORECASE)

    # Remove special characters
    title = re.sub(r'[^\w\s]', ' ', title)

    # Normalize whitespace
    title = ' '.join(title.split())

    return title.lower().strip()


def are_similar_titles(title1: str, title2: str, threshold: float = 0.8) -> bool:
    """
    Check if two job titles are similar enough to be considered duplicates.

    Args:
        title1: First job title
        title2: Second job title
        threshold: Similarity threshold (0.0 - 1.0)

    Returns:
        True if titles are similar, False otherwise
    """
    norm1 = normalize_title(title1)
    norm2 = normalize_title(title2)

    similarity = SequenceMatcher(None, norm1, norm2).ratio()
    return similarity >= threshold


def parse_salary(salary_str: str) -> int:
    """
    Parse salary string to get minimum salary value.

    Args:
        salary_str: Salary string (e.g., "$180,000 - $220,000" or "$180K")

    Returns:
        Minimum salary as integer, or 0 if cannot parse
    """
    if not salary_str:
        return 0

    # Extract all numbers from the string
    numbers = re.findall(r'\$?(\d+(?:,\d{3})*(?:\.\d+)?)\s*[kK]?', salary_str)

    if not numbers:
        return 0

    # Take the first number (minimum)
    num_str = numbers[0].replace(',', '')
    value = float(num_str)

    # Check if it's in thousands (K notation or value < 1000)
    if 'k' in salary_str.lower() or 'K' in salary_str:
        value *= 1000
    elif value < 1000:
        value *= 1000

    return int(value)


def deduplicate_jobs(jobs: List[Dict[str, Any]], min_salary: int = 180000) -> List[Dict[str, Any]]:
    """
    Deduplicate job listings and filter by minimum salary.

    Deduplication logic:
    - Same company + similar title = duplicate
    - Keep the job with more complete information

    Args:
        jobs: List of job dictings from various sources
        min_salary: Minimum salary threshold (default: $180,000)

    Returns:
        Deduplicated and filtered list of jobs
    """
    # Filter by salary first
    filtered_jobs = []
    for job in jobs:
        salary = parse_salary(job.get('salary', ''))
        # If no salary listed, keep it (user will evaluate manually)
        # If salary listed, must meet minimum
        if salary == 0 or salary >= min_salary:
            filtered_jobs.append(job)

    # Deduplicate by company + title
    unique_jobs = []
    seen_combinations = set()

    for job in filtered_jobs:
        company_norm = normalize_company_name(job.get('company', ''))

        # Check if we've seen this company before
        is_duplicate = False
        for seen_company, seen_title in seen_combinations:
            if company_norm == seen_company and are_similar_titles(job.get('title', ''), seen_title):
                is_duplicate = True
                break

        if not is_duplicate:
            unique_jobs.append(job)
            seen_combinations.add((company_norm, job.get('title', '')))

    # Sort by posted date (newest first)
    def get_posted_date(job):
        return job.get('posted_date', '1970-01-01')

    unique_jobs.sort(key=get_posted_date, reverse=True)

    return unique_jobs


def main():
    """
    CLI interface for deduplication.

    Usage:
        python deduplicate_results.py < jobs.json > unique_jobs.json
        python deduplicate_results.py --min-salary 200000 < jobs.json

    Input: JSON array of jobs from stdin
    Output: Deduplicated JSON array to stdout
    """
    min_salary = 180000

    # Parse command line args
    if '--min-salary' in sys.argv:
        idx = sys.argv.index('--min-salary')
        if idx + 1 < len(sys.argv):
            min_salary = int(sys.argv[idx + 1])

    # Read jobs from stdin
    jobs = json.load(sys.stdin)

    print(f"Input: {len(jobs)} jobs", file=sys.stderr)
    print(f"Minimum salary: ${min_salary:,}", file=sys.stderr)

    # Deduplicate
    unique_jobs = deduplicate_jobs(jobs, min_salary)

    # Output to stdout
    print(json.dumps(unique_jobs, indent=2))

    print(f"\nOutput: {len(unique_jobs)} unique jobs", file=sys.stderr)
    print(f"Removed: {len(jobs) - len(unique_jobs)} duplicates/low-salary", file=sys.stderr)


if __name__ == "__main__":
    main()
