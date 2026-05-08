from __future__ import annotations

import pandas as pd

from founder_hiring_pipeline.utils import lower_text


def plan_for_role(row: pd.Series) -> dict[str, str]:
    function = lower_text(row.get("function"))
    if "gtm" in function or "sales" in function:
        first_30 = "Learn ICP, review pipeline, shadow calls, and produce first account plan."
        first_60 = "Own a small pipeline segment and improve messaging or follow-up process."
        first_90 = "Deliver repeatable pipeline or conversion improvement tied to founder-approved targets."
        metrics = "Qualified pipeline created, follow-up SLA, conversion movement, founder confidence."
    elif "revops" in function or "systems" in function:
        first_30 = "Audit CRM fields, handoffs, reports, and operating gaps."
        first_60 = "Ship first reporting and handoff improvements with owners."
        first_90 = "Create a reliable operating layer for weekly revenue or customer review."
        metrics = "Field completeness, report adoption, fewer owner gaps, faster weekly review."
    elif "customer" in function:
        first_30 = "Review customer health, onboarding, renewals, and support patterns."
        first_60 = "Own a focused account segment and improve risk visibility."
        first_90 = "Reduce founder escalation load and improve renewal or activation process."
        metrics = "At-risk accounts reviewed, save plans created, activation or renewal risk reduced."
    elif "product" in function:
        first_30 = "Review customer feedback, roadmap context, and decision principles."
        first_60 = "Run discovery and convert feedback into roadmap decisions."
        first_90 = "Ship or validate top roadmap priorities with clear customer evidence."
        metrics = "Roadmap decisions made, discovery completed, product risk reduced."
    else:
        first_30 = "Learn operating cadence, shadow founder, and map current bottlenecks."
        first_60 = "Own one high-leverage operating workflow end to end."
        first_90 = "Reduce founder load and create a repeatable operating cadence."
        metrics = "Founder time saved, workflow shipped, owner clarity, weekly execution quality."
    return {
        "first_30_days": first_30,
        "first_60_days": first_60,
        "first_90_days": first_90,
        "success_metrics": metrics,
        "founder_checkpoints": "Day 7 expectation check; day 30 scorecard review; day 60 execution review; day 90 role reset.",
        "risk_to_manage": str(row.get("hiring_risk")),
    }


def generate_thirty_sixty_ninety(scored_roles: pd.DataFrame) -> pd.DataFrame:
    rows: list[dict[str, object]] = []
    for _, role in scored_roles.iterrows():
        plan = plan_for_role(role)
        rows.append({
            "role_id": role["role_id"],
            "role_title": role["role_title"],
            **plan,
        })
    return pd.DataFrame(rows)
