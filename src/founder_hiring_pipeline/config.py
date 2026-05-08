from __future__ import annotations

from pathlib import Path
from typing import Any

import yaml


REQUIRED_COMPANY_KEYS = {
    "company_name",
    "stage",
    "team_size",
    "business_model",
    "current_hiring_goals",
    "founder_operating_constraints",
    "hiring_budget_sensitivity",
    "priority_functions",
    "roles_to_avoid_for_now",
    "startup_fit_definition",
    "ownership_signal_definition",
    "must_have_culture_signals",
    "disqualifying_signals",
    "trial_project_policy",
    "reference_check_policy",
    "offer_risk_thresholds",
    "review_cadence",
    "tools_used",
    "sensitive_data_note",
}

REQUIRED_WEIGHT_KEYS = {
    "role_urgency",
    "business_impact",
    "founder_time_impact",
    "manual_hours",
    "automation_alternative",
    "outsourcing_alternative",
    "ninety_day_outcome_clarity",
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
    "compensation_fit",
    "notice_period_fit",
    "location_fit",
    "trial_project_score",
    "reference_signal",
    "risk_flags",
}


def load_yaml(path: str | Path) -> dict[str, Any]:
    file_path = Path(path)
    if not file_path.exists():
        raise FileNotFoundError(f"Config file not found: {file_path}")
    data = yaml.safe_load(file_path.read_text(encoding="utf-8")) or {}
    if not isinstance(data, dict):
        raise ValueError(f"Config file must be a YAML mapping: {file_path}")
    return data


def load_company_config(path: str | Path) -> dict[str, Any]:
    config = load_yaml(path)
    missing = sorted(REQUIRED_COMPANY_KEYS.difference(config))
    if missing:
        raise ValueError(f"Company config is missing required keys: {', '.join(missing)}")
    return config


def load_scoring_config(path: str | Path) -> dict[str, Any]:
    config = load_yaml(path)
    weights = config.get("weights")
    if not isinstance(weights, dict):
        raise ValueError("Scoring config must contain a weights mapping.")
    missing = sorted(REQUIRED_WEIGHT_KEYS.difference(weights))
    if missing:
        raise ValueError(f"Scoring config is missing required weights: {', '.join(missing)}")
    return config
