#!/usr/bin/env python3
"""
Dice Job Search Script
Wrapper around Dice MCP connector for job searching.
"""

import json
import sys
from typing import List, Dict, Any


def search_dice(
    keyword: str,
    location: str = "Remote",
    posted_days: str = "SEVEN"
) -> List[Dict[str, Any]]:
    """
    Search Dice for jobs matching the keyword.

    NOTE: This is a wrapper script. In practice, Claude Code will call
    the Dice MCP connector directly. This script provides a fallback
    interface for testing or batch processing.

    Args:
        keyword: Job search keyword (e.g., "Senior Program Manager")
        location: Job location (default: "Remote")
        posted_days: Posted date filter - "ONE", "SEVEN", "THIRTY" (default: "SEVEN")

    Returns:
        List of job postings with standardized fields
    """
    # In real usage, this would call the Dice MCP connector
    # For now, return empty list with structure documentation

    print(f"Searching Dice for: {keyword}", file=sys.stderr)
    print(f"  Location: {location}", file=sys.stderr)
    print(f"  Posted within: {posted_days} days", file=sys.stderr)

    # Expected output format from Dice MCP connector:
    # [
    #     {
    #         "title": "Principal Program Manager",
    #         "company": "Tech Company",
    #         "location": "Remote",
    #         "salary": "$190,000 - $240,000",
    #         "description": "Full job description...",
    #         "url": "https://dice.com/...",
    #         "posted_date": "2024-01-18",
    #         "source": "dice"
    #     },
    #     ...
    # ]

    return []


def main():
    """
    CLI interface for Dice search.

    Usage:
        python search_dice.py <keyword> [location] [posted_days]

    Output: JSON array of job postings to stdout
    """
    if len(sys.argv) < 2:
        print("Usage: python search_dice.py <keyword> [location] [posted_days]", file=sys.stderr)
        sys.exit(1)

    keyword = sys.argv[1]
    location = sys.argv[2] if len(sys.argv) > 2 else "Remote"
    posted_days = sys.argv[3] if len(sys.argv) > 3 else "SEVEN"

    results = search_dice(keyword, location, posted_days)

    # Output JSON to stdout
    print(json.dumps(results, indent=2))

    print(f"\nFound {len(results)} results", file=sys.stderr)


if __name__ == "__main__":
    main()
