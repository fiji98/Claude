#!/usr/bin/env python3
"""
Classify Role
Applies classification thresholds and auto-skip rules to scored roles.
"""

import json
import sys
import re
from typing import Dict, Any, Optional


def check_auto_skip_sales_bd(job_data: Dict[str, Any]) -> Optional[str]:
    """Check for sales/business development focus."""
    title = job_data.get('title', '').lower()
    description = job_data.get('description', '').lower()

    sales_patterns = [
        r'sales\s+operations',
        r'revenue\s+operations',
        r'gtm\s+program',
        r'go[\s-]?to[\s-]?market',
        r'partner\s+program.*business\s+development',
        r'pre[\s-]?sales',
        r'post[\s-]?sales',
    ]

    for pattern in sales_patterns:
        if re.search(pattern, title) or re.search(pattern, description):
            return "Sales/Business Development Focus"

    return None


def check_auto_skip_hr_ops(job_data: Dict[str, Any]) -> Optional[str]:
    """Check for HR operations/people enablement focus."""
    title = job_data.get('title', '').lower()
    description = job_data.get('description', '').lower()

    hr_patterns = [
        r'people\s+operations',
        r'talent\s+operations',
        r'hr\s+systems',
        r'hris',
        r'employee\s+experience',
        r'talent\s+program',
    ]

    for pattern in hr_patterns:
        if re.search(pattern, title) or re.search(pattern, description):
            return "HR Operations/People Enablement"

    return None


def check_auto_skip_deep_technical(job_data: Dict[str, Any]) -> Optional[str]:
    """Check for deep technical implementation requirements."""
    description = job_data.get('description', '').lower()

    # This overlaps with gate check but looks for even stronger signals
    deep_tech_patterns = [
        r'daily\s+(coding|scripting)',
        r'hands[\s-]?on\s+(coding|development|scripting).*required',
        r'write.*code.*daily',
        r'system\s+administration',
        r'devops\s+engineer',
    ]

    for pattern in deep_tech_patterns:
        if re.search(pattern, description):
            return "Deep Technical Implementation Required"

    return None


def check_auto_skip_clearance(job_data: Dict[str, Any]) -> Optional[str]:
    """Check for security clearance requirements."""
    description = job_data.get('description', '')

    clearance_patterns = [
        r'(active\s+)?(TS/SCI|secret|top\s+secret)\s+(clearance\s+)?required',
        r'must\s+(have|possess).*clearance',
        r'clearance\s+required',
    ]

    for pattern in clearance_patterns:
        if re.search(pattern, description, re.IGNORECASE):
            return "Security Clearance Required"

    return None


def check_auto_skip_certification(job_data: Dict[str, Any]) -> Optional[str]:
    """Check for required certifications not held."""
    description = job_data.get('description', '')

    # Look for "required" certifications (not "preferred")
    cert_patterns = [
        r'PMP\s+(certification\s+)?required',
        r'(must\s+have|required?).*\bPMP\b',
        r'(must\s+have|required?).*certified',
        r'certification.*required',
    ]

    for pattern in cert_patterns:
        if re.search(pattern, description, re.IGNORECASE):
            # Check if it's actually required vs preferred
            match = re.search(pattern, description, re.IGNORECASE)
            if match and 'preferred' not in description[max(0, match.start()-50):match.end()+50].lower():
                return "Required Certification Not Held"

    return None


def check_auto_skip_location(job_data: Dict[str, Any]) -> Optional[str]:
    """Check for geographic constraints."""
    location = job_data.get('location', '').lower()
    description = job_data.get('description', '').lower()

    # Check if remote or Houston, TX
    if 'remote' in location:
        return None

    if 'houston' in location and 'tx' in location:
        return None

    # Check if on-site required
    if 'on-site' in description or 'onsite' in description or 'in-office' in description:
        if 'required' in description or 'must' in description:
            return "Geographic Constraint (On-site required, non-target location)"

    return None


def apply_auto_skip_rules(job_data: Dict[str, Any]) -> Optional[str]:
    """
    Apply all auto-skip rules.

    Args:
        job_data: Job information dictionary

    Returns:
        Auto-skip reason if any rule triggers, None otherwise
    """
    # Check each rule in order
    rules = [
        check_auto_skip_sales_bd,
        check_auto_skip_hr_ops,
        check_auto_skip_deep_technical,
        check_auto_skip_clearance,
        check_auto_skip_certification,
        check_auto_skip_location,
    ]

    for rule in rules:
        reason = rule(job_data)
        if reason:
            return reason

    return None


def classify_role(job_data: Dict[str, Any], score: float, gate_triggered: bool = False) -> Dict[str, Any]:
    """
    Classify role based on score and auto-skip rules.

    Args:
        job_data: Job information dictionary
        score: Total score (0-25 scale)
        gate_triggered: Whether technical platform ownership gate was triggered

    Returns:
        Classification result:
        {
            "tier": 1|2|3,
            "classification_name": "Pursue Aggressively" | "Selective Apply" | "Skip",
            "auto_skip": None | "reason string",
            "action": "Action description",
            "time_investment": "X hours"
        }
    """
    # Check auto-skip rules first
    auto_skip_reason = apply_auto_skip_rules(job_data)

    # If gate triggered, note it
    if gate_triggered:
        auto_skip_reason = "Technical Platform Ownership"

    # Determine tier based on score
    if score >= 22:
        tier = 1
        classification_name = "Pursue Aggressively"
        action = "Customize resume, apply within 24-48 hours"
        time_investment = "2-3 hours"
    elif score >= 18:
        tier = 2
        classification_name = "Selective Apply (Low Expectation)"
        action = "Use standard tailored resume, apply within 1 week"
        time_investment = "30-60 minutes"
    else:
        tier = 3
        classification_name = "Skip"
        action = "Archive for future reference, do not apply"
        time_investment = "0 minutes"

    # If auto-skip triggered, override to Tier 3
    if auto_skip_reason:
        action = f"Skip - {auto_skip_reason}"
        tier = 3
        classification_name = "Skip (Auto-skip triggered)"
        time_investment = "0 minutes"

    return {
        "tier": tier,
        "classification_name": classification_name,
        "auto_skip": auto_skip_reason,
        "action": action,
        "time_investment": time_investment,
        "score": score,
    }


def main():
    """
    CLI interface for role classification.

    Usage:
        python classify_role.py < role_data.json

    Input JSON format:
    {
        "job": {
            "title": "Senior Program Manager",
            "company": "TechCo",
            "description": "...",
            "location": "Remote"
        },
        "score": 21.5,
        "gate_triggered": false
    }

    Output: JSON with classification
    """
    # Read data from stdin
    data = json.load(sys.stdin)

    job_data = data.get('job', {})
    score = data.get('score', 0)
    gate_triggered = data.get('gate_triggered', False)

    # Classify
    result = classify_role(job_data, score, gate_triggered)

    # Output to stdout
    print(json.dumps(result, indent=2))

    # Summary to stderr
    print(f"\nScore: {score}/25", file=sys.stderr)
    print(f"Classification: Tier {result['tier']} - {result['classification_name']}", file=sys.stderr)
    if result['auto_skip']:
        print(f"Auto-skip: {result['auto_skip']}", file=sys.stderr)
    print(f"Action: {result['action']}", file=sys.stderr)


if __name__ == "__main__":
    main()
