#!/usr/bin/env python3
"""
Check Past Scores
Wrapper around conversation_search to find previously scored roles.
"""

import json
import sys
from typing import Optional, Dict, Any


def check_past_score(company: str, title: str) -> Optional[Dict[str, Any]]:
    """
    Check if this role has been scored in past conversations.

    NOTE: This is a wrapper script. In practice, Claude Code will call
    the conversation_search MCP tool directly. This script provides a
    fallback interface for documentation and testing.

    Args:
        company: Company name
        title: Job title

    Returns:
        Dictionary with past score data if found, None otherwise
        {
            "score": 21.5,
            "classification": "Tier 2",
            "conversation_id": "...",
            "date_scored": "2024-01-15"
        }
    """
    # In real usage, this would call conversation_search MCP tool
    # Search query would be: "{company} {title}"

    print(f"Checking past scores for:", file=sys.stderr)
    print(f"  Company: {company}", file=sys.stderr)
    print(f"  Title: {title}", file=sys.stderr)

    # This is a placeholder - actual implementation would:
    # 1. Call conversation_search with query=f"{company} {title}"
    # 2. Parse results to find scoring data
    # 3. Extract score, classification, and metadata
    # 4. Return structured data

    return None


def main():
    """
    CLI interface for checking past scores.

    Usage:
        python check_past_scores.py "Company Name" "Job Title"

    Output: JSON with past score if found, or null
    """
    if len(sys.argv) < 3:
        print("Usage: python check_past_scores.py <company> <title>", file=sys.stderr)
        sys.exit(1)

    company = sys.argv[1]
    title = sys.argv[2]

    result = check_past_score(company, title)

    # Output JSON to stdout
    print(json.dumps(result, indent=2))

    if result:
        print(f"\nFound past score: {result['score']}/25", file=sys.stderr)
    else:
        print("\nNo past score found", file=sys.stderr)


if __name__ == "__main__":
    main()
