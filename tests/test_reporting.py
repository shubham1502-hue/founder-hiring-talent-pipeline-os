from pathlib import Path

import pandas as pd

from founder_hiring_pipeline.candidate_scoring import score_candidates
from founder_hiring_pipeline.config import load_company_config, load_scoring_config
from founder_hiring_pipeline.ingest import load_candidates_csv, load_roles_csv
from founder_hiring_pipeline.onboarding_plan import generate_thirty_sixty_ninety
from founder_hiring_pipeline.reporting import build_founder_hiring_memo, generate_score_explanations, write_outputs
from founder_hiring_pipeline.role_scoring import score_roles


ROOT = Path(__file__).resolve().parents[1]


def _scored():
    company = load_company_config(ROOT / "config" / "company_profile.yml")
    scoring = load_scoring_config(ROOT / "config" / "scoring_rules.yml")
    roles = score_roles(load_roles_csv(ROOT / "data" / "sample_roles.csv"), scoring)
    candidates = score_candidates(load_candidates_csv(ROOT / "data" / "sample_candidates.csv"), roles, scoring)
    return company, roles, candidates


def test_thirty_sixty_ninety_plan_generation() -> None:
    _, roles, _ = _scored()
    plan = generate_thirty_sixty_ninety(roles)

    assert len(plan) == len(roles)
    assert {"first_30_days", "first_60_days", "first_90_days", "success_metrics"}.issubset(plan.columns)


def test_memo_generation() -> None:
    company, roles, candidates = _scored()
    memo = build_founder_hiring_memo(roles, candidates, company)

    assert "## Executive summary" in memo
    assert "## Recommended next 7-day actions" in memo
    assert "founder review" in memo.lower()


def test_score_explanations_generation() -> None:
    _, roles, candidates = _scored()
    explanations = generate_score_explanations(roles, candidates)

    assert {"role", "candidate"} == set(explanations["entity_type"])
    assert explanations["recommended_next_action"].str.len().min() > 0


def test_write_outputs(tmp_path: Path) -> None:
    company, roles, candidates = _scored()
    outputs = write_outputs(roles, candidates, company, tmp_path)

    assert len(outputs) == 11
    assert (tmp_path / "founder_hiring_memo.md").exists()
    scorecard = pd.read_csv(tmp_path / "candidate_scorecard.csv")
    assert "recommended_next_action" in scorecard.columns
