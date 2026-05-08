from pathlib import Path

from founder_hiring_pipeline.candidate_scoring import score_candidates
from founder_hiring_pipeline.config import load_scoring_config
from founder_hiring_pipeline.ingest import load_candidates_csv, load_roles_csv
from founder_hiring_pipeline.interview import generate_interview_loop
from founder_hiring_pipeline.role_scoring import score_roles


ROOT = Path(__file__).resolve().parents[1]


def test_interview_loop_generation() -> None:
    scoring = load_scoring_config(ROOT / "config" / "scoring_rules.yml")
    roles = score_roles(load_roles_csv(ROOT / "data" / "sample_roles.csv"), scoring)
    candidates = score_candidates(load_candidates_csv(ROOT / "data" / "sample_candidates.csv"), roles, scoring)

    plan = generate_interview_loop(candidates, roles)

    assert not plan.empty
    assert "Founder interview" in set(plan["interview_stage"])
    assert plan["suggested_question_or_exercise"].str.len().min() > 0
