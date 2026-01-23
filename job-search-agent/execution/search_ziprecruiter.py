#!/usr/bin/env python3
"""
ZipRecruiter Job Search Script - STUB
Placeholder for future ZipRecruiter MCP connector integration.
"""

import json
import sys
from typing import List, Dict, Any


def search_ziprecruiter(keyword: str, location: str = "Remote") -> List[Dict[str, Any]]:
    """
    Search ZipRecruiter for jobs matching the keyword.

    NOTE: This is a STUB. ZipRecruiter MCP connector not yet available.
    Returns empty list. Implement when connector is available.

    Args:
        keyword: Job search keyword
        location: Job location (default: "Remote")

    Returns:
        List of job postings (currently empty)
    """
    print(f"[STUB] ZipRecruiter search not yet implemented", file=sys.stderr)
    print(f"  Would search for: {keyword}", file=sys.stderr)
    print(f"  Location: {location}", file=sys.stderr)

    return []


def main():
    """CLI interface for ZipRecruiter search (stub)."""
    if len(sys.argv) < 2:
        print("Usage: python search_ziprecruiter.py <keyword> [location]", file=sys.stderr)
        sys.exit(1)

    keyword = sys.argv[1]
    location = sys.argv[2] if len(sys.argv) > 2 else "Remote"

    results = search_ziprecruiter(keyword, location)
    print(json.dumps(results, indent=2))


if __name__ == "__main__":
    main()
