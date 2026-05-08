from __future__ import annotations

import pandas as pd

from founder_hiring_pipeline.utils import as_number, lower_text, normalize_text


def reference_priority(candidate: pd.Series, role: pd.Series) -> str:
    decision = normalize_text(candidate.get("recommended_decision"))
    risk = as_number(candidate.get("risk_score"))
    role_type = lower_text(role.get("role_type"))
    function = lower_text(role.get("function"))
    comp = as_number(candidate.get("compensation_expectation"))
    if decision == "Founder review needed" or risk >= 75 or "leadership" in role_type or "founding" in role_type:
        return "High"
    if comp >= 120000 or "sales" in function or "customer" in function or risk >= 55:
        return "Medium"
    if decision in {"Strong advance", "Advance with targeted check"}:
        return "Medium"
    return "Low"


def reference_questions(candidate: pd.Series) -> str:
    return (
        "What did this person fully own; how did they behave with ambiguity; "
        "where did they need support; would you hire them into an early-stage team again?"
    )


def generate_reference_check_queue(scored_candidates: pd.DataFrame, scored_roles: pd.DataFrame) -> pd.DataFrame:
    role_lookup = scored_roles.set_index("role_id")
    rows: list[dict[str, object]] = []
    for _, candidate in scored_candidates.iterrows():
        if normalize_text(candidate.get("recommended_decision")) in {"Reject", "Hold warm"}:
            continue
        role = role_lookup.loc[candidate["role_id"]]
        priority = reference_priority(candidate, role)
        if priority == "Low":
            continue
        reason = []
        if normalize_text(candidate.get("recommended_decision")) == "Founder review needed":
            reason.append("Founder review needed")
        if as_number(candidate.get("risk_score")) >= 55:
            reason.append("Risk score needs validation")
        if lower_text(role.get("role_type")) in {"leadership", "founding", "founding team"}:
            reason.append("Senior or high-ambiguity role")
        if as_number(candidate.get("compensation_expectation")) >= 120000:
            reason.append("High compensation expectation")
        rows.append({
            "candidate_id": candidate["candidate_id"],
            "candidate_name": candidate["candidate_name"],
            "role_title": role["role_title"],
            "reference_check_priority": priority,
            "reason": "; ".join(reason) if reason else "Advance decision needs external validation",
            "questions_to_ask": reference_questions(candidate),
            "risk_to_validate": normalize_text(candidate.get("risk_flags")) or "Ownership and startup fit",
            "owner": "Founder or hiring manager",
        })
    return pd.DataFrame(rows)
