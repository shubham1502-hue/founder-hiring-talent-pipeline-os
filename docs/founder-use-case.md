# Founder Use Case

This example uses synthetic and fictionalized data.

## Situation

A seed-stage founder has eight possible roles and thirty candidates across RevOps, Customer Success, Founder Office, GTM, Product Operations, Data, Support Operations, and Product.

The founder feels hiring pressure because customer handoffs are messy, revenue reporting is manual, and founder time is being pulled into operations. The team also has several candidates with mixed signals: strong logos but weak ambiguity tolerance, strong operators without big-brand resumes, and promising candidates who need practical evidence before a decision.

## How the founder uses the repo

1. Replace data/sample_roles.csv with current open or possible roles.
2. Replace data/sample_candidates.csv with the candidate pipeline.
3. Edit config/company_profile.yml to define startup fit, hiring goals, risk thresholds, and trial project policy.
4. Run make run.
5. Open outputs/founder_hiring_memo.md.

## What the founder learns

The memo shows which roles are truly urgent, which roles should be automated or outsourced first, which candidates need founder review, and which candidates need trial projects or reference checks.

The founder can then use:
- outputs/role_priority_scorecard.csv to decide which roles become active searches
- outputs/founder_candidate_review_queue.csv to run the weekly candidate review
- outputs/interview_loop_plan.csv to make interviews test real evidence
- outputs/trial_project_queue.csv to assign practical work where signals are unclear
- outputs/score_explanations.csv to understand why each recommendation was made

## Example decision

The founder may learn that a RevOps role and Customer Success role are hire-now priorities, while a support operations role should be automated first. A candidate with strong execution and public proof of work may advance, while a candidate with stronger logos but weak ambiguity tolerance may require a trial project or rejection.

The output is not a final hiring decision. It is a structured operating review that helps the founder decide what evidence is still missing.
