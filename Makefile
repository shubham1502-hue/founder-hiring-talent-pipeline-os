PYTHON ?= python3

.PHONY: install run demo test clean

install:
	$(PYTHON) -m pip install -e ".[dev]"

run:
	PYTHONPATH=src $(PYTHON) -m founder_hiring_pipeline.cli run --roles data/sample_roles.csv --candidates data/sample_candidates.csv --company-config config/company_profile.yml --scoring-config config/scoring_rules.yml --output-dir outputs

demo:
	PYTHONPATH=src $(PYTHON) -m founder_hiring_pipeline.cli demo

test:
	PYTHONPATH=src $(PYTHON) -m pytest

clean:
	rm -f outputs/*.csv outputs/*.md
	find . -type d -name "__pycache__" -prune -exec rm -rf {} +
	find . -type d -name ".pytest_cache" -prune -exec rm -rf {} +
