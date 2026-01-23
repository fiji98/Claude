#!/usr/bin/env python3
"""
Format Output
Generates markdown report from scored and classified job results.
"""

import json
import sys
from typing import List, Dict, Any
from datetime import datetime


def format_search_summary(data: Dict[str, Any]) -> str:
    """Generate search summary section."""
    keywords = data.get('keywords_searched', [])
    sources = data.get('sources_used', [])
    total_found = data.get('total_jobs_found', 0)
    unique_jobs = data.get('unique_jobs', 0)

    section = "# Daily Job Search Report\n\n"
    section += f"**Date:** {datetime.now().strftime('%Y-%m-%d')}\n\n"
    section += "## Search Summary\n\n"
    section += f"- **Keywords Searched:** {len(keywords)}\n"

    for kw in keywords:
        section += f"  - {kw}\n"

    section += f"\n- **Sources Used:** {', '.join(sources)}\n"
    section += f"- **Total Jobs Found:** {total_found}\n"
    section += f"- **Unique Jobs (after dedup):** {unique_jobs}\n\n"

    return section


def format_high_priority_roles(roles: List[Dict[str, Any]]) -> str:
    """Format high-priority (20+) new roles section."""
    if not roles:
        return "## NEW High-Priority Roles (20+)\n\nNo high-priority roles found in this search.\n\n"

    section = f"## NEW High-Priority Roles (Score 20+)\n\n"
    section += f"Found **{len(roles)}** high-priority roles:\n\n"

    for i, role in enumerate(roles, 1):
        job = role.get('job', {})
        score_data = role.get('score_data', {})
        classification = role.get('classification', {})

        section += f"### {i}. {job.get('title', 'Unknown Title')} at {job.get('company', 'Unknown Company')}\n\n"
        section += f"**Score:** {score_data.get('total_score', 0)}/25\n"
        section += f"**Classification:** {classification.get('classification_name', 'Unknown')}\n"
        section += f"**Location:** {job.get('location', 'Not specified')}\n"
        section += f"**Salary:** {job.get('salary', 'Not listed')}\n"
        section += f"**Posted:** {job.get('posted_date', 'Unknown')}\n"
        section += f"**Apply:** {job.get('url', 'No URL')}\n\n"

        section += "**Score Breakdown:**\n"
        breakdown = score_data.get('breakdown', {})
        for category, value in breakdown.items():
            section += f"- {category.replace('_', ' ').title()}: {value}\n"

        section += f"\n**Action:** {classification.get('action', 'Unknown')}\n"
        section += f"**Time Investment:** {classification.get('time_investment', 'Unknown')}\n\n"

        section += "---\n\n"

    return section


def format_previously_scored(roles: List[Dict[str, Any]]) -> str:
    """Format previously scored roles section."""
    if not roles:
        return "## Roles Already Scored\n\nNo previously scored roles encountered.\n\n"

    section = f"## Roles Already Scored (from past conversations)\n\n"
    section += f"Found **{len(roles)}** roles that were previously evaluated:\n\n"

    for role in roles:
        job = role.get('job', {})
        past_score = role.get('past_score', {})

        section += f"- **{job.get('company', 'Unknown')} - {job.get('title', 'Unknown')}**\n"
        section += f"  - Previous Score: {past_score.get('score', 0)}/25\n"
        section += f"  - Classification: {past_score.get('classification', 'Unknown')}\n"
        section += f"  - Date Scored: {past_score.get('date_scored', 'Unknown')}\n\n"

    return section


def format_top_five_to_pursue(all_roles: List[Dict[str, Any]]) -> str:
    """Format top 5 roles to pursue (all sources combined)."""
    # Sort by score descending
    sorted_roles = sorted(
        all_roles,
        key=lambda r: r.get('score_data', {}).get('total_score', 0),
        reverse=True
    )

    # Take top 5 that aren't auto-skipped
    top_five = [
        r for r in sorted_roles
        if not r.get('classification', {}).get('auto_skip')
    ][:5]

    if not top_five:
        return "## Current Top 5 to Pursue\n\nNo roles meet pursuit criteria.\n\n"

    section = "## Current Top 5 to Pursue\n\n"
    section += "Ranked by score (excluding auto-skipped roles):\n\n"

    for i, role in enumerate(top_five, 1):
        job = role.get('job', {})
        score = role.get('score_data', {}).get('total_score', 0)
        classification = role.get('classification', {})

        section += f"{i}. **{job.get('company', 'Unknown')} - {job.get('title', 'Unknown')}** "
        section += f"(Score: {score}/25)\n"
        section += f"   - {classification.get('action', 'Unknown')}\n"
        section += f"   - Apply: {job.get('url', 'No URL')}\n\n"

    return section


def format_filtered_out(data: Dict[str, Any]) -> str:
    """Format roles filtered out section."""
    filtered = data.get('filtered_counts', {})

    section = "## Roles Filtered Out\n\n"
    section += f"- **Below salary threshold:** {filtered.get('low_salary', 0)}\n"
    section += f"- **Duplicates removed:** {filtered.get('duplicates', 0)}\n"
    section += f"- **Auto-skip triggered:** {filtered.get('auto_skip', 0)}\n"

    auto_skip_reasons = filtered.get('auto_skip_reasons', {})
    if auto_skip_reasons:
        section += "\n**Auto-skip breakdown:**\n"
        for reason, count in auto_skip_reasons.items():
            section += f"  - {reason}: {count}\n"

    section += f"\n- **Below score threshold (<18):** {filtered.get('low_score', 0)}\n\n"

    return section


def format_action_items(high_priority: List[Dict[str, Any]], top_five: List[Dict[str, Any]]) -> str:
    """Generate action items section."""
    section = "## Immediate Action Items\n\n"

    section += "### This Week\n\n"
    if high_priority:
        section += f"1. **Apply to {min(2, len(high_priority))} high-priority roles** (Score 22+)\n"
        for i, role in enumerate(high_priority[:2], 1):
            job = role.get('job', {})
            section += f"   - {job.get('company', 'Unknown')} - {job.get('title', 'Unknown')}\n"
    else:
        section += "- No high-priority roles to apply to this week\n"

    section += "\n### Next Week\n\n"
    if len(high_priority) > 2:
        section += "1. **Apply to remaining high-priority roles**\n"
        for i, role in enumerate(high_priority[2:5], 1):
            job = role.get('job', {})
            section += f"   - {job.get('company', 'Unknown')} - {job.get('title', 'Unknown')}\n"
    elif top_five:
        section += "1. **Consider applying to Tier 2 roles** (Score 18-22)\n"
        tier_2 = [
            r for r in top_five
            if 18 <= r.get('score_data', {}).get('total_score', 0) < 22
        ][:3]
        for role in tier_2:
            job = role.get('job', {})
            section += f"   - {job.get('company', 'Unknown')} - {job.get('title', 'Unknown')}\n"
    else:
        section += "- Continue searching for better matches\n"

    section += "\n"
    return section


def generate_markdown_report(data: Dict[str, Any]) -> str:
    """
    Generate complete markdown report.

    Args:
        data: Complete job search results
        {
            "keywords_searched": [...],
            "sources_used": [...],
            "total_jobs_found": 100,
            "unique_jobs": 47,
            "new_high_priority": [...],  # Score 20+
            "previously_scored": [...],
            "all_roles": [...],
            "filtered_counts": {...}
        }

    Returns:
        Markdown formatted report
    """
    report = ""

    # Search summary
    report += format_search_summary(data)

    # High-priority roles
    high_priority = data.get('new_high_priority', [])
    report += format_high_priority_roles(high_priority)

    # Previously scored
    previously_scored = data.get('previously_scored', [])
    report += format_previously_scored(previously_scored)

    # Top 5 to pursue
    all_roles = data.get('all_roles', [])
    report += format_top_five_to_pursue(all_roles)

    # Filtered out
    report += format_filtered_out(data)

    # Action items
    report += format_action_items(high_priority, all_roles[:5])

    return report


def main():
    """
    CLI interface for report generation.

    Usage:
        python format_output.py < results.json > report.md

    Input: JSON with complete job search results
    Output: Markdown report to stdout
    """
    # Read data from stdin
    data = json.load(sys.stdin)

    # Generate report
    report = generate_markdown_report(data)

    # Output to stdout
    print(report)

    # Stats to stderr
    print(f"\nReport generated successfully", file=sys.stderr)
    print(f"High-priority roles: {len(data.get('new_high_priority', []))}", file=sys.stderr)
    print(f"Total unique roles: {data.get('unique_jobs', 0)}", file=sys.stderr)


if __name__ == "__main__":
    main()
