from __future__ import annotations

from pathlib import Path
from typing import Any

import pandas as pd

from founder_hiring_pipeline.candidate_scoring import candidate_scorecard
from founder_hiring_pipeline.interview import generate_interview_loop
from founder_hiring_pipeline.onboarding_plan import generate_thirty_sixty_ninety
from founder_hiring_pipeline.reference import generate_reference_check_queue
from founder_hiring_pipeline.role_scoring import role_priority_scorecard
from founder_hiring_pipeline.trial_project import generate_trial_project_queue
from founder_hiring_pipeline.utils import as_number, join_unique, lower_text, normalize_text


def founder_question(candidate: pd.Series) -> str:
    decision = normalize_text(candidate.get("recommended_decision"))
    if decision == "Founder review needed":
        return "Is the upside strong enough to accept the startup-fit or offer risk?"
    if decision == "Trial project first":
        return "What must the trial prove before we advance?"
    if decision == "Strong advance":
        return "Are references and compensation clean enough to move toward offer?"
    if decision == "Advance with targeted check":
        return "Which weak signal must the next interview test?"
    return "Should this candidate stay warm or exit the process?"


def risk_to_check(candidate: pd.Series) -> str:
    risk = normalize_text(candidate.get("risk_flags"))
    if risk and lower_text(risk) != "none":
        return risk
    if as_number(candidate.get("startup_fit_score")) < 60:
        return "Startup fit and ambiguity tolerance"
    if as_number(candidate.get("risk_score")) >= 55:
        return "Risk score drivers"
    return "Reference consistency and role fit"


def generate_founder_candidate_review_queue(scored_candidates: pd.DataFrame) -> pd.DataFrame:
    mask = scored_candidates["recommended_decision"].isin([
        "Founder review needed",
        "Strong advance",
        "Advance with targeted check",
        "Trial project first",
    ])
    queue = scored_candidates[mask].copy()
    queue = queue.sort_values(["risk_score", "candidate_fit_score", "offer_readiness_score"], ascending=[False, False, False])
    rows: list[dict[str, object]] = []
    for rank, (_, row) in enumerate(queue.iterrows(), start=1):
        due = "Today" if row["recommended_decision"] == "Founder review needed" else "This week"
        rows.append({
            "priority_rank": rank,
            "candidate_id": row["candidate_id"],
            "candidate_name": row["candidate_name"],
            "role_title": row["role_title"],
            "decision": row["recommended_decision"],
            "reason": row["score_interpretation"],
            "founder_question_to_answer": founder_question(row),
            "risk_to_check": risk_to_check(row),
            "next_step": row["recommended_next_action"],
            "owner": "Founder" if row["recommended_decision"] == "Founder review needed" else "Hiring manager",
            "due_timing": due,
        })
    return pd.DataFrame(rows)


def generate_offer_risk_summary(scored_candidates: pd.DataFrame) -> pd.DataFrame:
    rows: list[dict[str, object]] = []
    for _, row in scored_candidates.iterrows():
        if row["recommended_decision"] not in {"Strong advance", "Advance with targeted check", "Founder review needed"}:
            continue
        risk = as_number(row.get("risk_score"))
        if risk >= 75:
            offer_risk = "High"
            action = "Do not offer until founder reviews risk, references, compensation, and role fit."
        elif risk >= 50:
            offer_risk = "Medium"
            action = "Resolve targeted risk before offer."
        else:
            offer_risk = "Low"
            action = "Offer path can continue after references and final scorecard review."
        rows.append({
            "candidate_id": row["candidate_id"],
            "candidate_name": row["candidate_name"],
            "role_title": row["role_title"],
            "offer_readiness_score": row["offer_readiness_score"],
            "compensation_fit": "Check" if "above budget" in lower_text(row.get("risk_flags")) else "Fit",
            "notice_period_fit": "Check" if as_number(row.get("notice_period_days")) > 45 else "Fit",
            "location_fit": row["location_fit"],
            "risk_flags": row["risk_flags"],
            "offer_risk": offer_risk,
            "recommended_offer_action": action,
        })
    return pd.DataFrame(rows)


def generate_score_explanations(scored_roles: pd.DataFrame, scored_candidates: pd.DataFrame) -> pd.DataFrame:
    rows: list[dict[str, object]] = []
    for _, role in scored_roles.iterrows():
        rows.append({
            "entity_type": "role",
            "entity_id": role["role_id"],
            "entity_name": role["role_title"],
            "score_drivers": f"priority {role['role_priority_score']}; clarity {role['role_clarity_score']}; urgency {role['urgency']}; impact {role['revenue_or_operating_impact']}; founder time {role['founder_time_impact']}",
            "risk_drivers": f"hiring risk: {role['hiring_risk']}; automation possible: {role['automation_possible']}; outsourcing possible: {role['outsourcing_possible']}",
            "recommendation_reason": role["reason"],
            "recommended_next_action": role["next_step"],
            "score_interpretation": f"{role['role_priority_category']} with alternative path {role['alternative_path']}.",
        })
    for _, candidate in scored_candidates.iterrows():
        rows.append({
            "entity_type": "candidate",
            "entity_id": candidate["candidate_id"],
            "entity_name": candidate["candidate_name"],
            "score_drivers": f"candidate fit {candidate['candidate_fit_score']}; startup fit {candidate['startup_fit_score']}; role fit {candidate['role_fit_score']}; execution {candidate['execution_score']}",
            "risk_drivers": f"risk score {candidate['risk_score']}; risk flags {candidate['risk_flags']}; compensation expectation {candidate['compensation_expectation']}; notice period {candidate['notice_period_days']}",
            "recommendation_reason": candidate["score_interpretation"],
            "recommended_next_action": candidate["recommended_next_action"],
            "score_interpretation": candidate["score_interpretation"],
        })
    return pd.DataFrame(rows)


def _markdown_table(df: pd.DataFrame, columns: list[str], limit: int = 10) -> str:
    if df.empty:
        return "No items found.\n"
    view = df[columns].head(limit).copy()
    header = "| " + " | ".join(columns) + " |"
    separator = "| " + " | ".join(["---"] * len(columns)) + " |"
    rows = []
    for _, row in view.iterrows():
        cells = [normalize_text(row.get(column)).replace("|", "/") for column in columns]
        rows.append("| " + " | ".join(cells) + " |")
    return "\n".join([header, separator, *rows]) + "\n"


def build_founder_hiring_memo(scored_roles: pd.DataFrame, scored_candidates: pd.DataFrame, company_config: dict[str, Any]) -> str:
    roles = role_priority_scorecard(scored_roles)
    candidates = candidate_scorecard(scored_candidates)
    founder_queue = generate_founder_candidate_review_queue(scored_candidates)
    trial_queue = generate_trial_project_queue(scored_candidates, scored_roles)
    reference_queue = generate_reference_check_queue(scored_candidates, scored_roles)
    offer_risk = generate_offer_risk_summary(scored_candidates)
    interview = generate_interview_loop(scored_candidates, scored_roles)
    reject_hold = candidates[candidates["recommended_decision"].isin(["Reject", "Hold warm"])]
    lines = [
        "# Founder Hiring Memo",
        "",
        "## Executive summary",
        f"- Synthetic demo data for {company_config.get('company_name')} includes {len(scored_roles)} roles and {len(scored_candidates)} candidates.",
        f"- {(roles['role_priority_category'] == 'Hire now').sum()} roles are hire-now priorities.",
        f"- {len(founder_queue)} candidates need founder or hiring manager review this week.",
        f"- {len(trial_queue)} candidates need trial projects and {len(reference_queue)} need reference checks.",
        "",
        "## How to use this memo",
        "1. Confirm which roles are active searches and which should be solved differently.",
        "2. Review the founder candidate queue before adding new interviews.",
        "3. Assign each trial project, reference check, and offer risk to an owner.",
        "4. Update the hiring tracker with decision, next step, due timing, and evidence gap.",
        "",
        "## Roles to hire now",
        _markdown_table(roles[roles["role_priority_category"] == "Hire now"], ["role_title", "function", "role_priority_score", "reason", "next_step"], 8),
        "## Roles to define better first",
        _markdown_table(roles[roles["role_priority_category"].isin(["Define better first", "Delay or solve differently"])], ["role_title", "role_priority_category", "alternative_path", "reason", "next_step"], 8),
        "## Candidates needing founder review",
        _markdown_table(founder_queue, ["priority_rank", "candidate_name", "role_title", "decision", "founder_question_to_answer", "next_step"], 12),
        "## Strongest candidates by role",
        _markdown_table(candidates.sort_values("candidate_fit_score", ascending=False), ["candidate_name", "role_title", "candidate_fit_score", "startup_fit_score", "recommended_decision", "recommended_next_action"], 12),
        "## Candidates to trial project",
        _markdown_table(trial_queue, ["candidate_name", "role_title", "reason", "trial_project_brief", "due_timing"], 10),
        "## Candidates to reject or hold warm",
        _markdown_table(reject_hold, ["candidate_name", "role_title", "candidate_fit_score", "recommended_decision", "recommended_next_action"], 10),
        "## Main hiring risks",
        _markdown_table(offer_risk, ["candidate_name", "role_title", "offer_risk", "risk_flags", "recommended_offer_action"], 10),
        "## Interview loop recommendations",
        _markdown_table(interview, ["role_title", "candidate_name", "interview_stage", "signal_to_test", "suggested_question_or_exercise"], 10),
        "## Reference checks to run",
        _markdown_table(reference_queue, ["candidate_name", "role_title", "reference_check_priority", "risk_to_validate", "owner"], 10),
        "## Recommended next 7-day actions",
        "1. Confirm which hire-now roles are truly open and which need sharper outcomes.",
        "2. Review the founder candidate queue and decide advance, trial, hold, or reject.",
        "3. Assign trial projects with a deadline and evaluation rubric.",
        "4. Run reference checks for high-risk, senior, customer-facing, or offer-track candidates.",
        "5. Update the hiring tracker with owner, next step, due date, and score explanation.",
        "",
    ]
    return "\n".join(lines)


def build_hiring_operating_review(scored_roles: pd.DataFrame, scored_candidates: pd.DataFrame) -> str:
    roles = role_priority_scorecard(scored_roles)
    candidates = generate_founder_candidate_review_queue(scored_candidates)
    trial_queue = generate_trial_project_queue(scored_candidates, scored_roles)
    reference_queue = generate_reference_check_queue(scored_candidates, scored_roles)
    lines = [
        "# Hiring Operating Review",
        "",
        "## Weekly hiring review agenda",
        "- Review role priority and whether the role should be hired, automated, outsourced, delayed, merged, or redefined.",
        "- Review candidate decisions and evidence quality.",
        "- Assign interviews, trial projects, reference checks, and offer risk owners.",
        "",
        "## Roles to discuss",
        _markdown_table(roles, ["role_title", "role_priority_category", "alternative_path", "next_step"], 10),
        "## Candidates to discuss",
        _markdown_table(candidates, ["priority_rank", "candidate_name", "role_title", "decision", "next_step"], 12),
        "## Decisions needed",
        "- Which roles move from possible to active search?",
        "- Which candidates advance, run a trial project, stay warm, or get rejected?",
        "- Which risks require founder review before an offer?",
        "",
        "## Trial projects in progress",
        _markdown_table(trial_queue, ["candidate_name", "role_title", "trial_project_brief", "due_timing"], 10),
        "## Reference checks needed",
        _markdown_table(reference_queue, ["candidate_name", "role_title", "reference_check_priority", "questions_to_ask", "owner"], 10),
        "## Owners and due dates",
        _markdown_table(candidates, ["candidate_name", "role_title", "owner", "due_timing", "next_step"], 12),
        "## What to update in ATS or tracker",
        "- Role priority, alternative path, and scorecard owner.",
        "- Candidate decision, next step, risk to check, and due date.",
        "- Interview stage, trial project brief, reference owner, and offer risk.",
        "",
    ]
    return "\n".join(lines)


def write_outputs(scored_roles: pd.DataFrame, scored_candidates: pd.DataFrame, company_config: dict[str, Any], output_dir: str | Path) -> dict[str, Path]:
    output_path = Path(output_dir)
    output_path.mkdir(parents=True, exist_ok=True)
    outputs = {
        "role_priority_scorecard": output_path / "role_priority_scorecard.csv",
        "candidate_scorecard": output_path / "candidate_scorecard.csv",
        "founder_candidate_review_queue": output_path / "founder_candidate_review_queue.csv",
        "interview_loop_plan": output_path / "interview_loop_plan.csv",
        "trial_project_queue": output_path / "trial_project_queue.csv",
        "reference_check_queue": output_path / "reference_check_queue.csv",
        "offer_risk_summary": output_path / "offer_risk_summary.csv",
        "thirty_sixty_ninety_plan": output_path / "thirty_sixty_ninety_plan.csv",
        "score_explanations": output_path / "score_explanations.csv",
        "founder_hiring_memo": output_path / "founder_hiring_memo.md",
        "hiring_operating_review": output_path / "hiring_operating_review.md",
    }
    role_priority_scorecard(scored_roles).to_csv(outputs["role_priority_scorecard"], index=False)
    candidate_scorecard(scored_candidates).to_csv(outputs["candidate_scorecard"], index=False)
    generate_founder_candidate_review_queue(scored_candidates).to_csv(outputs["founder_candidate_review_queue"], index=False)
    generate_interview_loop(scored_candidates, scored_roles).to_csv(outputs["interview_loop_plan"], index=False)
    generate_trial_project_queue(scored_candidates, scored_roles).to_csv(outputs["trial_project_queue"], index=False)
    generate_reference_check_queue(scored_candidates, scored_roles).to_csv(outputs["reference_check_queue"], index=False)
    generate_offer_risk_summary(scored_candidates).to_csv(outputs["offer_risk_summary"], index=False)
    generate_thirty_sixty_ninety(scored_roles).to_csv(outputs["thirty_sixty_ninety_plan"], index=False)
    generate_score_explanations(scored_roles, scored_candidates).to_csv(outputs["score_explanations"], index=False)
    outputs["founder_hiring_memo"].write_text(build_founder_hiring_memo(scored_roles, scored_candidates, company_config), encoding="utf-8")
    outputs["hiring_operating_review"].write_text(build_hiring_operating_review(scored_roles, scored_candidates), encoding="utf-8")
    return outputs
