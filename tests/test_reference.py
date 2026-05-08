from pathlib import Path

from founder_hiring_pipeline.candidate_scoring import score_candidates
from founder_hiring_pipeline.config import load_scoring_config
from founder_hiring_pipeline.ingest import load_candidates_csv, load_roles_csv
from founder_hiring_pipeline.reference import generate_reference_check_queue, reference_priority
from founder_hiring_pipeline.role_scoring import score_roles


ROOT = Path(__file__).resolve().parents[1]


def test_reference_check_priority_logic() -> None:
    scoring = load_scoring_config(ROOT / "config" / "scoring_rules.yml")
    roles = score_roles(load_roles_csv(ROOT / "data" / "sample_roles.csv"), scoring)
    candidates = score_candidates(load_candidates_csv(ROOT / "data" / "sample_candidates.csv"), roles, scoring)
    role_lookup = roles.set_index("role_id")
    candidate = candidates.set_index("candidate_id").loc["C028"]

    assert reference_priority(candidate, role_lookup.loc[candidate["role_id"]]) == "High"


def test_reference_check_queue_has_questions() -> None:
    scoring = load_scoring_config(ROOT / "config" / "scoring_rules.yml")
    roles = score_roles(load_roles_csv(ROOT / "data" / "sample_roles.csv"), scoring)
    candidates = score_candidates(load_candidates_csv(ROOT / "data" / "sample_candidates.csv"), roles, scoring)

    queue = generate_reference_check_queue(candidates, roles)

    assert not queue.empty
    assert queue["questions_to_ask"].str.contains("ambiguity").any()
