from __future__ import annotations

import pandas as pd

from founder_hiring_pipeline.utils import as_number, lower_text, normalize_text


def trial_project_needed(candidate: pd.Series, role: pd.Series) -> bool:
    decision = normalize_text(candidate.get("recommended_decision"))
    if decision in {"Trial project first", "Founder review needed"}:
        return True
    if as_number(candidate.get("candidate_fit_score")) >= 70 and lower_text(candidate.get("proof_of_work")) in {"none", "limited", "some"}:
        return True
    if lower_text(candidate.get("ambiguity_signal")) in {"weak", "low", "mixed"} and as_number(candidate.get("candidate_fit_score")) >= 65:
        return True
    if lower_text(candidate.get("domain_fit")) in {"weak", "low", "limited"} and lower_text(candidate.get("ownership_signal")) in {"strong", "high"}:
        return True
    if lower_text(role.get("startup_stage_fit_needed")) == "high" and lower_text(candidate.get("startup_experience")) in {"corporate", "none"}:
        return True
    return False


def trial_project_brief(role: pd.Series) -> str:
    function = lower_text(role.get("function"))
    title = normalize_text(role.get("role_title"))
    if "gtm" in function or "sales" in function:
        return f"Create a 7-day pipeline or messaging plan for the {title} role."
    if "revops" in function:
        return f"Map a messy CRM handoff and propose a simple operating fix for the {title} role."
    if "customer" in function:
        return f"Create a save or onboarding plan for a difficult customer scenario for the {title} role."
    if "product" in function:
        return f"Prioritize 10 customer feedback items and explain build, validate, defer, or reject decisions for the {title} role."
    return f"Turn a founder brief into a 7-day execution plan for the {title} role."


def generate_trial_project_queue(scored_candidates: pd.DataFrame, scored_roles: pd.DataFrame) -> pd.DataFrame:
    role_lookup = scored_roles.set_index("role_id")
    rows: list[dict[str, object]] = []
    for _, candidate in scored_candidates.iterrows():
        role = role_lookup.loc[candidate["role_id"]]
        needed = trial_project_needed(candidate, role)
        if not needed:
            continue
        reason = []
        if normalize_text(candidate.get("recommended_decision")) == "Trial project first":
            reason.append("Decision requires practical evidence")
        if lower_text(candidate.get("proof_of_work")) in {"none", "limited", "some"}:
            reason.append("Proof of work is not strong enough")
        if lower_text(candidate.get("startup_experience")) in {"corporate", "none"}:
            reason.append("Startup-fit signal needs validation")
        if lower_text(candidate.get("domain_fit")) in {"weak", "low", "limited"}:
            reason.append("Domain fit needs validation")
        rows.append({
            "candidate_id": candidate["candidate_id"],
            "candidate_name": candidate["candidate_name"],
            "role_title": role["role_title"],
            "trial_project_needed": "Yes",
            "reason": "; ".join(reason) if reason else "Candidate decision is not obvious",
            "trial_project_brief": trial_project_brief(role),
            "expected_output": "One concise memo, artifact, or working plan that shows judgment and execution.",
            "evaluation_criteria": "Clarity, prioritization, ownership, speed, role judgment, and founder-ready communication.",
            "due_timing": "3 to 5 business days",
        })
    return pd.DataFrame(rows)
