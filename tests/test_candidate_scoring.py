from pathlib import Path

from founder_hiring_pipeline.candidate_scoring import candidate_scorecard, score_candidates
from founder_hiring_pipeline.config import load_scoring_config
from founder_hiring_pipeline.ingest import load_candidates_csv, load_roles_csv
from founder_hiring_pipeline.role_scoring import score_roles


ROOT = Path(__file__).resolve().parents[1]


def _scored_candidates():
    scoring = load_scoring_config(ROOT / "config" / "scoring_rules.yml")
    roles = score_roles(load_roles_csv(ROOT / "data" / "sample_roles.csv"), scoring)
    candidates = load_candidates_csv(ROOT / "data" / "sample_candidates.csv")
    return score_candidates(candidates, roles, scoring)


def test_candidate_scoring_boundaries() -> None:
    scored = _scored_candidates()

    for column in [
        "candidate_fit_score",
        "startup_fit_score",
        "role_fit_score",
        "execution_score",
        "risk_score",
        "offer_readiness_score",
    ]:
        assert scored[column].between(0, 100).all()


def test_startup_fit_logic_rewards_ownership_and_ambiguity() -> None:
    scored = _scored_candidates().set_index("candidate_id")

    assert scored.loc["C009", "startup_fit_score"] > scored.loc["C012", "startup_fit_score"]
    assert scored.loc["C028", "recommended_decision"] == "Founder review needed"


def test_candidate_scorecard_has_actionable_decisions() -> None:
    scorecard = candidate_scorecard(_scored_candidates())

    assert "recommended_next_action" in scorecard.columns
    assert scorecard["recommended_next_action"].str.len().min() > 0
    assert "Strong advance" in set(scorecard["recommended_decision"])
