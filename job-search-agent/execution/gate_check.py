#!/usr/bin/env python3
"""
Gate Check - Technical Platform Ownership Detection
Analyzes job descriptions for technical platform ownership signals.
"""

import json
import sys
import re
from typing import Dict, Any, List


def check_criterion_1(description: str) -> bool:
    """
    Criterion 1: Managing IT engineers directly.

    Signals:
    - Direct reports are software engineers, SREs, or DevOps engineers
    - "Build and lead the platform engineering team"
    - People management of technical staff
    """
    patterns = [
        r'manage\s+(a\s+)?team\s+of\s+(software\s+)?engineers',
        r'direct\s+reports?.*engineers?',
        r'build\s+and\s+lead.*engineering\s+team',
        r'hiring.*engineers?',
        r'growing.*engineering\s+team',
        r'lead\s+(a\s+team\s+of\s+)?\d+\+?\s+engineers?',
        r'people\s+management.*engineers?',
    ]

    for pattern in patterns:
        if re.search(pattern, description, re.IGNORECASE):
            return True

    return False


def check_criterion_2(description: str) -> bool:
    """
    Criterion 2: Final authority on platform configuration/architecture.

    Signals:
    - "Own the technical architecture"
    - Final decision-maker on platform design
    - "Responsible for platform strategy"
    """
    patterns = [
        r'own\s+(the\s+)?technical\s+architecture',
        r'own\s+(the\s+)?platform\s+architecture',
        r'final\s+authority.*architecture',
        r'responsible\s+for\s+platform\s+strategy',
        r'define.*technical\s+architecture',
        r'architect.*platform',
        r'technical\s+decision[\s-]?maker',
        r'drive\s+technical\s+direction',
    ]

    for pattern in patterns:
        if re.search(pattern, description, re.IGNORECASE):
            return True

    return False


def check_criterion_3(description: str) -> bool:
    """
    Criterion 3: Platform reliability/uptime accountability.

    Signals:
    - On-call rotation for platform issues
    - SLAs/SLOs are your metrics
    - "Ensure 99.9% uptime"
    """
    patterns = [
        r'on[\s-]?call',
        r'SLA|SLO',
        r'uptime.*\d+\.?\d*%',
        r'availability.*\d+\.?\d*%',
        r'responsible\s+for.*reliability',
        r'ensure.*uptime',
        r'platform\s+reliability',
        r'incident\s+response',
        r'production\s+support',
    ]

    for pattern in patterns:
        if re.search(pattern, description, re.IGNORECASE):
            return True

    return False


def check_criterion_4(description: str) -> bool:
    """
    Criterion 4: Day-one technical platform expertise required.

    Signals:
    - "Must have deep experience with Kubernetes"
    - "Expert-level AWS/Azure/GCP knowledge required"
    - "Hands-on Docker/Terraform experience required"
    """
    patterns = [
        r'(must\s+have|required?).*deep\s+(knowledge|experience).*\b(kubernetes|k8s|docker|terraform|ansible)\b',
        r'expert[\s-]?level.*(AWS|Azure|GCP|cloud)',
        r'(must\s+have|required?).*hands[\s-]?on.*(kubernetes|docker|terraform|infrastructure)',
        r'(must\s+have|required?).*\d+\+?\s+years?.*(kubernetes|docker|AWS|Azure|GCP)',
        r'deep\s+technical\s+expertise.*required',
        r'(must\s+have|required?).*expert.*\b(IaC|infrastructure\s+as\s+code)\b',
    ]

    for pattern in patterns:
        if re.search(pattern, description, re.IGNORECASE):
            return True

    return False


def check_criterion_5(description: str) -> bool:
    """
    Criterion 5: Hands-on technical implementation ownership.

    Signals:
    - Write IaC code regularly
    - Configure CI/CD pipelines directly
    - "Roll up sleeves and implement solutions"
    """
    patterns = [
        r'write.*\b(code|scripts?|IaC|terraform|ansible)\b',
        r'hands[\s-]?on.*(coding|implementation|development)',
        r'roll\s+up\s+(your\s+)?sleeves',
        r'configure.*\b(CI/CD|pipelines?|infrastructure)\b',
        r'implement.*\b(infrastructure|platform|systems?)\b',
        r'day[\s-]?to[\s-]?day.*\b(coding|scripting|implementation)\b',
        r'build.*\b(infrastructure|platform|pipelines?)\b',
    ]

    for pattern in patterns:
        if re.search(pattern, description, re.IGNORECASE):
            return True

    return False


def gate_check(job_description: str) -> Dict[str, Any]:
    """
    Check if job triggers technical platform ownership gate.

    Args:
        job_description: Full job description text

    Returns:
        Dictionary with gate check results:
        {
            "triggers_gate": bool,  # True if 2+ criteria met
            "criteria_met": int,    # Number of criteria met (0-5)
            "details": {
                "criterion_1": bool,  # Managing IT engineers
                "criterion_2": bool,  # Platform architecture authority
                "criterion_3": bool,  # Reliability accountability
                "criterion_4": bool,  # Deep technical expertise required
                "criterion_5": bool   # Hands-on implementation
            }
        }
    """
    criteria = {
        "criterion_1": check_criterion_1(job_description),
        "criterion_2": check_criterion_2(job_description),
        "criterion_3": check_criterion_3(job_description),
        "criterion_4": check_criterion_4(job_description),
        "criterion_5": check_criterion_5(job_description),
    }

    criteria_met = sum(criteria.values())
    triggers_gate = criteria_met >= 2

    return {
        "triggers_gate": triggers_gate,
        "criteria_met": criteria_met,
        "details": criteria,
        "action": "Cap score at 14/25 and auto-skip" if triggers_gate else "Proceed with normal scoring"
    }


def main():
    """
    CLI interface for gate check.

    Usage:
        python gate_check.py < job_description.txt
        python gate_check.py "job description text here"

    Output: JSON with gate check results
    """
    if len(sys.argv) > 1:
        # Description provided as argument
        description = ' '.join(sys.argv[1:])
    else:
        # Read from stdin
        description = sys.stdin.read()

    result = gate_check(description)

    # Output JSON to stdout
    print(json.dumps(result, indent=2))

    # Summary to stderr
    print(f"\nCriteria met: {result['criteria_met']}/5", file=sys.stderr)
    print(f"Triggers gate: {'YES' if result['triggers_gate'] else 'NO'}", file=sys.stderr)

    if result['triggers_gate']:
        print("\n⚠️  GATE TRIGGERED - Cap score at 14/25", file=sys.stderr)


if __name__ == "__main__":
    main()
