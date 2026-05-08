# Scoring Methodology

The scoring system is deterministic and editable.

## Inputs

The system uses:
- data/sample_roles.csv
- data/sample_candidates.csv
- config/company_profile.yml
- config/scoring_rules.yml

No paid API, hidden model, or LLM is required.

## Role scoring

Role priority score uses:
- role urgency
- business impact
- founder time impact
- manual hours
- automation alternative
- outsourcing alternative
- 90-day outcome clarity

Role categories:
- 80 to 100: Hire now
- 60 to 79: Start search
- 40 to 59: Define better first
- Below 40: Delay or solve differently

Alternative paths:
- Hire
- Automate first
- Outsource first
- Redefine role
- Delay
- Merge with existing role

## Candidate scoring

Candidate fit score uses:
- relevant experience
- proof of work
- startup experience
- ownership signal
- ambiguity signal
- execution signal
- analytical signal
- communication signal
- domain fit
- tool fit
- compensation fit
- notice period fit
- location fit
- trial project score
- reference signal
- risk flags

## Risk scoring

Risk score increases when there are signals such as:
- above-budget compensation
- long notice period
- weak ambiguity tolerance
- weak ownership
- communication risk
- startup-fit risk

Higher risk is not an automatic reject. It means the founder needs stronger evidence before advancing.

## Score explanations

Open outputs/score_explanations.csv to see:
- score drivers
- risk drivers
- recommendation reason
- recommended next action
- score interpretation

Founders should use the scores as decision support, not as automatic hiring decisions.
