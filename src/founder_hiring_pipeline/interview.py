from __future__ import annotations

import pandas as pd

from founder_hiring_pipeline.utils import lower_text, normalize_text


def interview_exercise(function: str, role_type: str) -> tuple[str, str, str]:
    text = f"{function} {role_type}".lower()
    if "gtm" in text or "sales" in text:
        return (
            "GTM case",
            "Live messaging or pipeline prioritization exercise",
            "Frames ICP, writes clear message, and explains tradeoffs",
        )
    if "revops" in text or "systems" in text:
        return (
            "Systems case",
            "Map a messy funnel or handoff process and propose fields, owners, and reports",
            "Finds root cause, designs simple process, and avoids overengineering",
        )
    if "customer" in text or "success" in text:
        return (
            "Customer simulation",
            "Handle an escalation and convert it into owner-backed next actions",
            "Communicates clearly and protects customer trust",
        )
    if "product" in text:
        return (
            "Product prioritization case",
            "Turn customer signals into build, validate, defer, or reject decisions",
            "Uses evidence, tradeoffs, and clear decision logic",
        )
    if "analyst" in text or "finance" in text:
        return (
            "Analytical case",
            "Solve a structured business problem with a small dataset",
            "Shows clean assumptions, math, and decision implications",
        )
    return (
        "Execution case",
        "Create a 7-day operating plan from a messy founder brief",
        "Turns ambiguity into sequencing, owner actions, and risks",
    )


def generate_interview_loop(scored_candidates: pd.DataFrame, scored_roles: pd.DataFrame) -> pd.DataFrame:
    role_lookup = scored_roles.set_index("role_id")
    rows: list[dict[str, object]] = []
    candidates = scored_candidates[scored_candidates["recommended_decision"] != "Reject"].copy()
    for _, candidate in candidates.iterrows():
        role = role_lookup.loc[candidate["role_id"]]
        role_type = normalize_text(role.get("role_type"))
        function = normalize_text(role.get("function"))
        exercise_name, exercise, pass_signal = interview_exercise(function, role_type)
        if lower_text(role_type) in {"leadership", "founding", "founding team"} or lower_text(role.get("startup_stage_fit_needed")) == "high":
            rows.append({
                "role_id": candidate["role_id"],
                "role_title": role["role_title"],
                "candidate_id": candidate["candidate_id"],
                "candidate_name": candidate["candidate_name"],
                "interview_stage": "Founder interview",
                "interviewer_role": "Founder",
                "signal_to_test": "Ownership, ambiguity tolerance, slope, and mission fit",
                "suggested_question_or_exercise": "Tell me about a time you owned a messy business problem without a clear manager or playbook.",
                "pass_signal": "Gives specific actions, tradeoffs, mistakes, and measurable outcomes",
                "red_flag_signal": "Talks mainly about team brand, process, or approvals without owned outcomes",
            })
        rows.append({
            "role_id": candidate["role_id"],
            "role_title": role["role_title"],
            "candidate_id": candidate["candidate_id"],
            "candidate_name": candidate["candidate_name"],
            "interview_stage": exercise_name,
            "interviewer_role": "Functional owner",
            "signal_to_test": "Execution ability in the actual role context",
            "suggested_question_or_exercise": exercise,
            "pass_signal": pass_signal,
            "red_flag_signal": "Jumps to generic ideas, cannot prioritize, or avoids ownership",
        })
        rows.append({
            "role_id": candidate["role_id"],
            "role_title": role["role_title"],
            "candidate_id": candidate["candidate_id"],
            "candidate_name": candidate["candidate_name"],
            "interview_stage": "Scorecard debrief",
            "interviewer_role": "Hiring manager",
            "signal_to_test": "Must-have skills and risk flags",
            "suggested_question_or_exercise": f"Review must-have skills: {role.get('must_have_skills')}",
            "pass_signal": "Evidence maps to the role scorecard and 90-day outcomes",
            "red_flag_signal": "Strong resume but weak evidence for the actual 90-day outcomes",
        })
    return pd.DataFrame(rows)
