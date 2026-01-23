#!/usr/bin/env python3
"""
Calculate Score
Applies weighted scoring formula to role evaluation.
"""

import json
import sys
from typing import Dict, Any


def calculate_total_score(category_scores: Dict[str, float]) -> float:
    """
    Calculate weighted total score from category scores.

    Formula:
        Total = (Leadership × 0.40) +
                (Domain × 0.15) +
                (Technical Depth × 0.15) +
                (Culture × 0.15) +
                (Probability × 0.15)

    Args:
        category_scores: Dictionary with scores for each category (0-5 scale)
        {
            "leadership_alignment": 4.5,
            "domain_overlap": 5.0,
            "technical_depth_match": 4.0,
            "culture_org_fit": 4.0,
            "probability_of_progress": 4.0
        }

    Returns:
        Total score on 0-25 scale
    """
    weights = {
        "leadership_alignment": 0.40,
        "domain_overlap": 0.15,
        "technical_depth_match": 0.15,
        "culture_org_fit": 0.15,
        "probability_of_progress": 0.15,
    }

    # Validate category scores
    for category, score in category_scores.items():
        if category not in weights:
            print(f"Warning: Unknown category '{category}'", file=sys.stderr)
        if not 0 <= score <= 5:
            print(f"Warning: Score for '{category}' out of range: {score}", file=sys.stderr)

    # Calculate weighted sum
    total = 0.0
    for category, weight in weights.items():
        if category in category_scores:
            total += category_scores[category] * weight * 5  # Multiply by 5 to get 0-25 scale

    # Round to 2 decimal places
    return round(total, 2)


def validate_scoring(score_data: Dict[str, Any]) -> Dict[str, Any]:
    """
    Validate and process scoring data.

    Args:
        score_data: Dictionary with category scores and reasoning
        {
            "scores": {
                "leadership_alignment": 4.5,
                "domain_overlap": 5.0,
                ...
            },
            "reasoning": {
                "leadership_alignment": "Strong delivery focus...",
                ...
            }
        }

    Returns:
        Complete score result with total
    """
    if "scores" not in score_data:
        raise ValueError("Missing 'scores' in input data")

    scores = score_data["scores"]

    # Calculate total
    total_score = calculate_total_score(scores)

    # Build result
    result = {
        "category_scores": scores,
        "total_score": total_score,
        "reasoning": score_data.get("reasoning", {}),
        "breakdown": {
            "leadership_alignment": f"{scores.get('leadership_alignment', 0)}/5 × 40% = {scores.get('leadership_alignment', 0) * 0.40 * 5:.2f}",
            "domain_overlap": f"{scores.get('domain_overlap', 0)}/5 × 15% = {scores.get('domain_overlap', 0) * 0.15 * 5:.2f}",
            "technical_depth_match": f"{scores.get('technical_depth_match', 0)}/5 × 15% = {scores.get('technical_depth_match', 0) * 0.15 * 5:.2f}",
            "culture_org_fit": f"{scores.get('culture_org_fit', 0)}/5 × 15% = {scores.get('culture_org_fit', 0) * 0.15 * 5:.2f}",
            "probability_of_progress": f"{scores.get('probability_of_progress', 0)}/5 × 15% = {scores.get('probability_of_progress', 0) * 0.15 * 5:.2f}",
        }
    }

    return result


def main():
    """
    CLI interface for score calculation.

    Usage:
        python calculate_score.py < scores.json

    Input JSON format:
    {
        "scores": {
            "leadership_alignment": 4.5,
            "domain_overlap": 5.0,
            "technical_depth_match": 4.0,
            "culture_org_fit": 4.0,
            "probability_of_progress": 4.0
        },
        "reasoning": {
            "leadership_alignment": "Justification...",
            ...
        }
    }

    Output: JSON with total score and breakdown
    """
    # Read scores from stdin
    score_data = json.load(sys.stdin)

    # Calculate and validate
    result = validate_scoring(score_data)

    # Output to stdout
    print(json.dumps(result, indent=2))

    # Summary to stderr
    print(f"\nTotal Score: {result['total_score']}/25", file=sys.stderr)

    # Classification hint
    if result['total_score'] >= 22:
        print("Classification: Tier 1 (Pursue Aggressively)", file=sys.stderr)
    elif result['total_score'] >= 18:
        print("Classification: Tier 2 (Selective Apply)", file=sys.stderr)
    else:
        print("Classification: Tier 3 (Skip)", file=sys.stderr)


if __name__ == "__main__":
    main()
