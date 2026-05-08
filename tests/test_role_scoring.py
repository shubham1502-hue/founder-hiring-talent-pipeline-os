from pathlib import Path

from founder_hiring_pipeline.config import load_scoring_config
from founder_hiring_pipeline.ingest import load_roles_csv
from founder_hiring_pipeline.role_scoring import role_priority_scorecard, score_roles


ROOT = Path(__file__).resolve().parents[1]


def test_role_priority_scoring_boundaries() -> None:
    roles = load_roles_csv(ROOT / "data" / "sample_roles.csv")
    scoring = load_scoring_config(ROOT / "config" / "scoring_rules.yml")
    scored = score_roles(roles, scoring)

    assert scored["role_priority_score"].between(0, 100).all()
    assert scored["role_clarity_score"].between(0, 100).all()
    assert set(scored["role_priority_category"]).issubset(
        {"Hire now", "Start search", "Define better first", "Delay or solve differently"}
    )


def test_role_scorecard_identifies_hire_now_and_alternatives() -> None:
    roles = load_roles_csv(ROOT / "data" / "sample_roles.csv")
    scoring = load_scoring_config(ROOT / "config" / "scoring_rules.yml")
    scorecard = role_priority_scorecard(score_roles(roles, scoring))

    assert "Hire now" in set(scorecard["role_priority_category"])
    assert "Automate first" in set(scorecard["alternative_path"])
    assert scorecard.iloc[0]["role_priority_score"] >= scorecard.iloc[-1]["role_priority_score"]
