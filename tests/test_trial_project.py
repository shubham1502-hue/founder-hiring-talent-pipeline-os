from pathlib import Path

from founder_hiring_pipeline.candidate_scoring import score_candidates
from founder_hiring_pipeline.config import load_scoring_config
from founder_hiring_pipeline.ingest import load_candidates_csv, load_roles_csv
from founder_hiring_pipeline.role_scoring import score_roles
from founder_hiring_pipeline.trial_project import generate_trial_project_queue, trial_project_needed


ROOT = Path(__file__).resolve().parents[1]


def test_trial_project_detection() -> None:
    scoring = load_scoring_config(ROOT / "config" / "scoring_rules.yml")
    roles = score_roles(load_roles_csv(ROOT / "data" / "sample_roles.csv"), scoring)
    candidates = score_candidates(load_candidates_csv(ROOT / "data" / "sample_candidates.csv"), roles, scoring)
    role_lookup = roles.set_index("role_id")
    candidate = candidates.set_index("candidate_id").loc["C011"]

    assert trial_project_needed(candidate, role_lookup.loc[candidate["role_id"]])


def test_trial_project_queue_is_actionable() -> None:
    scoring = load_scoring_config(ROOT / "config" / "scoring_rules.yml")
    roles = score_roles(load_roles_csv(ROOT / "data" / "sample_roles.csv"), scoring)
    candidates = score_candidates(load_candidates_csv(ROOT / "data" / "sample_candidates.csv"), roles, scoring)

    queue = generate_trial_project_queue(candidates, roles)

    assert not queue.empty
    assert queue["trial_project_brief"].str.contains("role").all()
    assert queue["evaluation_criteria"].str.len().min() > 0
