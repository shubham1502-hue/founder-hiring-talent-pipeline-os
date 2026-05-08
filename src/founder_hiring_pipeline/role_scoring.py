from __future__ import annotations

from typing import Any

import pandas as pd

from founder_hiring_pipeline.utils import as_number, clamp, lower_text, normalize_text, weighted_average


URGENCY = {"critical": 100, "high": 85, "medium": 55, "low": 25}
IMPACT = {"critical": 100, "high": 85, "medium": 60, "low": 25}
YES_NO = {"yes": 100, "partial": 55, "no": 0}


def outcome_clarity_score(value: object) -> float:
    text = normalize_text(value)
    if len(text) >= 80 and any(word in lower_text(text) for word in ["deliver", "build", "own", "reduce", "increase", "launch"]):
        return 90
    if len(text) >= 40:
        return 65
    if text:
        return 35
    return 0


def role_priority_category(score: float) -> str:
    if score >= 80:
        return "Hire now"
    if score >= 60:
        return "Start search"
    if score >= 40:
        return "Define better first"
    return "Delay or solve differently"


def score_role_components(row: pd.Series) -> dict[str, float]:
    automation_possible = lower_text(row.get("automation_possible"))
    outsourcing_possible = lower_text(row.get("outsourcing_possible"))
    return {
        "role_urgency": URGENCY.get(lower_text(row.get("urgency")), 40),
        "business_impact": IMPACT.get(lower_text(row.get("revenue_or_operating_impact")), 40),
        "founder_time_impact": IMPACT.get(lower_text(row.get("founder_time_impact")), 40),
        "manual_hours": clamp(as_number(row.get("manual_hours_per_week")) / 25 * 100),
        "automation_alternative": 100 - YES_NO.get(automation_possible, 0),
        "outsourcing_alternative": 100 - YES_NO.get(outsourcing_possible, 0),
        "ninety_day_outcome_clarity": outcome_clarity_score(row.get("required_outcomes_90_days")),
    }


def role_clarity_score(row: pd.Series) -> float:
    scores = [
        100 if normalize_text(row.get("business_problem")) else 0,
        outcome_clarity_score(row.get("required_outcomes_90_days")),
        100 if normalize_text(row.get("must_have_skills")) else 0,
        100 if normalize_text(row.get("reporting_manager")) else 0,
        80 if normalize_text(row.get("compensation_band")) else 0,
    ]
    return round(sum(scores) / len(scores), 1)


def alternative_path(row: pd.Series, score: float, clarity: float) -> str:
    function = lower_text(row.get("function"))
    if clarity < 45:
        return "Redefine role"
    if score >= 60:
        return "Hire"
    if lower_text(row.get("automation_possible")) == "yes" and as_number(row.get("manual_hours_per_week")) <= 15:
        return "Automate first"
    if lower_text(row.get("outsourcing_possible")) == "yes":
        return "Outsource first"
    if "generalist" in function or "operations" in function:
        return "Merge with existing role"
    return "Delay"


def role_recommendation(category: str, path: str) -> str:
    if path == "Hire" and category == "Hire now":
        return "Open or accelerate the search now."
    if path == "Hire":
        return "Start search while tightening the scorecard."
    if path == "Automate first":
        return "Test automation before opening a full-time search."
    if path == "Outsource first":
        return "Use a contractor or agency before committing headcount."
    if path == "Redefine role":
        return "Clarify outcomes, manager, scorecard, and 90-day success before sourcing."
    if path == "Merge with existing role":
        return "Fold into an existing owner until the need is sharper."
    return "Delay until urgency or business impact increases."


def role_reason(row: pd.Series, score: float, clarity: float, path: str) -> str:
    return (
        f"{normalize_text(row.get('urgency'))} urgency; "
        f"{normalize_text(row.get('revenue_or_operating_impact'))} business impact; "
        f"{normalize_text(row.get('founder_time_impact'))} founder time impact; "
        f"{as_number(row.get('manual_hours_per_week')):.0f} manual hours per week; "
        f"clarity {clarity:.1f}; alternative path {path}; score {score:.1f}"
    )


def score_roles(roles: pd.DataFrame, scoring_config: dict[str, Any]) -> pd.DataFrame:
    weights = scoring_config.get("weights", {})
    scored = roles.copy()
    priority_scores: list[float] = []
    clarity_scores: list[float] = []
    paths: list[str] = []
    categories: list[str] = []
    recommendations: list[str] = []
    reasons: list[str] = []
    next_steps: list[str] = []

    role_weights = {key: weights[key] for key in [
        "role_urgency",
        "business_impact",
        "founder_time_impact",
        "manual_hours",
        "automation_alternative",
        "outsourcing_alternative",
        "ninety_day_outcome_clarity",
    ]}

    for _, row in scored.iterrows():
        score = weighted_average(score_role_components(row), role_weights)
        clarity = role_clarity_score(row)
        path = alternative_path(row, score, clarity)
        category = role_priority_category(score)
        recommendation = role_recommendation(category, path)
        priority_scores.append(score)
        clarity_scores.append(clarity)
        paths.append(path)
        categories.append(category)
        recommendations.append(recommendation)
        reasons.append(role_reason(row, score, clarity, path))
        next_steps.append(recommendation)

    scored["role_priority_score"] = priority_scores
    scored["role_priority_category"] = categories
    scored["hire_now_vs_later_recommendation"] = recommendations
    scored["role_clarity_score"] = clarity_scores
    scored["alternative_path"] = paths
    scored["reason"] = reasons
    scored["next_step"] = next_steps
    return scored


def role_priority_scorecard(scored_roles: pd.DataFrame) -> pd.DataFrame:
    columns = [
        "role_id",
        "role_title",
        "function",
        "role_priority_score",
        "role_priority_category",
        "hire_now_vs_later_recommendation",
        "role_clarity_score",
        "alternative_path",
        "reason",
        "next_step",
    ]
    return scored_roles[columns].sort_values(["role_priority_score", "role_clarity_score"], ascending=[False, False])
