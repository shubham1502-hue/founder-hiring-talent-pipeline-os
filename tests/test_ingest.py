from pathlib import Path

import pandas as pd
import pytest

from founder_hiring_pipeline.config import load_company_config, load_scoring_config
from founder_hiring_pipeline.ingest import CANDIDATE_COLUMNS, ROLE_COLUMNS, load_candidates_csv, load_roles_csv, validate_columns


ROOT = Path(__file__).resolve().parents[1]


def test_load_sample_csvs() -> None:
    roles = load_roles_csv(ROOT / "data" / "sample_roles.csv")
    candidates = load_candidates_csv(ROOT / "data" / "sample_candidates.csv")

    assert len(roles) >= 8
    assert len(candidates) >= 30
    assert set(ROLE_COLUMNS).issubset(roles.columns)
    assert set(CANDIDATE_COLUMNS).issubset(candidates.columns)


def test_required_column_validation() -> None:
    df = pd.DataFrame({"role_id": ["R001"]})

    with pytest.raises(ValueError, match="missing required columns"):
        validate_columns(df, ROLE_COLUMNS, "Roles")


def test_config_loading() -> None:
    company = load_company_config(ROOT / "config" / "company_profile.yml")
    scoring = load_scoring_config(ROOT / "config" / "scoring_rules.yml")

    assert company["company_name"] == "Synthetic Seed Stage SaaS Co"
    assert "startup_fit_definition" in company
    assert "weights" in scoring
    assert "ownership_signal" in scoring["weights"]
