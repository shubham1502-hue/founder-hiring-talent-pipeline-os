from __future__ import annotations

from pathlib import Path

import pandas as pd


ROLE_COLUMNS = [
    "role_id",
    "role_title",
    "function",
    "hiring_stage",
    "role_type",
    "urgency",
    "business_problem",
    "current_owner",
    "manual_hours_per_week",
    "revenue_or_operating_impact",
    "founder_time_impact",
    "automation_possible",
    "outsourcing_possible",
    "required_outcomes_90_days",
    "must_have_skills",
    "nice_to_have_skills",
    "startup_stage_fit_needed",
    "compensation_band",
    "location_preference",
    "reporting_manager",
    "hiring_risk",
    "notes",
]

CANDIDATE_COLUMNS = [
    "candidate_id",
    "candidate_name",
    "role_id",
    "current_stage",
    "source",
    "current_company_type",
    "years_experience",
    "relevant_experience",
    "proof_of_work",
    "startup_experience",
    "ownership_signal",
    "ambiguity_signal",
    "execution_signal",
    "analytical_signal",
    "communication_signal",
    "domain_fit",
    "tool_fit",
    "compensation_expectation",
    "notice_period_days",
    "location_fit",
    "availability",
    "interview_feedback",
    "trial_project_score",
    "reference_signal",
    "risk_flags",
    "founder_notes",
    "next_step",
]


def validate_columns(df: pd.DataFrame, required: list[str], label: str) -> None:
    missing = [column for column in required if column not in df.columns]
    if missing:
        raise ValueError(f"{label} CSV is missing required columns: {', '.join(missing)}")


def load_roles_csv(path: str | Path) -> pd.DataFrame:
    file_path = Path(path)
    if not file_path.exists():
        raise FileNotFoundError(f"Roles CSV not found: {file_path}")
    df = pd.read_csv(file_path, keep_default_na=False)
    validate_columns(df, ROLE_COLUMNS, "Roles")
    df["manual_hours_per_week"] = pd.to_numeric(df["manual_hours_per_week"], errors="coerce").fillna(0)
    return df


def load_candidates_csv(path: str | Path) -> pd.DataFrame:
    file_path = Path(path)
    if not file_path.exists():
        raise FileNotFoundError(f"Candidates CSV not found: {file_path}")
    df = pd.read_csv(file_path, keep_default_na=False)
    validate_columns(df, CANDIDATE_COLUMNS, "Candidates")
    for column in ["years_experience", "compensation_expectation", "notice_period_days", "trial_project_score"]:
        df[column] = pd.to_numeric(df[column], errors="coerce").fillna(0)
    return df
