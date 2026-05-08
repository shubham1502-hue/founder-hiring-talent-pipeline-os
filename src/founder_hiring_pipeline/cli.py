from __future__ import annotations

import argparse
from pathlib import Path

from founder_hiring_pipeline.candidate_scoring import score_candidates
from founder_hiring_pipeline.config import load_company_config, load_scoring_config
from founder_hiring_pipeline.ingest import load_candidates_csv, load_roles_csv
from founder_hiring_pipeline.reporting import write_outputs
from founder_hiring_pipeline.role_scoring import score_roles
from founder_hiring_pipeline.utils import project_root


def run_workflow(
    roles_path: str | Path,
    candidates_path: str | Path,
    company_config_path: str | Path,
    scoring_config_path: str | Path,
    output_dir: str | Path,
) -> dict[str, Path]:
    company_config = load_company_config(company_config_path)
    scoring_config = load_scoring_config(scoring_config_path)
    roles = load_roles_csv(roles_path)
    candidates = load_candidates_csv(candidates_path)
    scored_roles = score_roles(roles, scoring_config)
    scored_candidates = score_candidates(candidates, scored_roles, scoring_config)
    return write_outputs(scored_roles, scored_candidates, company_config, output_dir)


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Founder Hiring Talent Pipeline OS")
    subparsers = parser.add_subparsers(dest="command", required=True)
    run_parser = subparsers.add_parser("run", help="Run the hiring workflow.")
    run_parser.add_argument("--roles", required=True, help="Path to roles CSV.")
    run_parser.add_argument("--candidates", required=True, help="Path to candidates CSV.")
    run_parser.add_argument("--company-config", required=True, help="Path to company profile YAML.")
    run_parser.add_argument("--scoring-config", required=True, help="Path to scoring rules YAML.")
    run_parser.add_argument("--output-dir", required=True, help="Directory for generated outputs.")
    subparsers.add_parser("demo", help="Run on the included synthetic sample data.")
    return parser


def main() -> None:
    parser = build_parser()
    args = parser.parse_args()
    root = project_root()
    if args.command == "demo":
        outputs = run_workflow(
            root / "data" / "sample_roles.csv",
            root / "data" / "sample_candidates.csv",
            root / "config" / "company_profile.yml",
            root / "config" / "scoring_rules.yml",
            root / "outputs",
        )
    else:
        outputs = run_workflow(args.roles, args.candidates, args.company_config, args.scoring_config, args.output_dir)
    print("Generated hiring talent pipeline outputs:")
    for output in outputs.values():
        print(f"- {output}")
    print("Open outputs/founder_hiring_memo.md first.")


if __name__ == "__main__":
    main()
