# Founder Hiring Talent Pipeline OS

Hiring operating system for founders who need to decide what role to hire, which candidates deserve review, and what evidence should drive the decision.

Use this after the team has decided a capacity gap may need headcount. It is not an ATS. It is a founder decision layer for role priority, candidate signal, interview design, trial projects, references, offer risk, and first 90-day expectations.

Replace two CSVs, edit one YAML file, run one command, and open the founder hiring memo.

## Start here

| Reader | Open first | Why | CTA |
| --- | --- | --- | --- |
| Founder | `outputs/founder_hiring_memo.md` | See role priorities, candidate decisions, risks, and next actions in one review. | Pick the role or candidate that needs founder judgment this week. |
| Non-technical operator | `docs/role-scorecard-template.md` | Define roles before comparing candidates. | Copy the scorecard and map one open role. |
| Technical operator | `Makefile` | See the demo, run, install, and test commands. | Run `make demo`, then inspect `outputs/role_priority_scorecard.csv`. |
| Hiring manager | `outputs/score_explanations.csv` | See why role and candidate recommendations were assigned. | Review score explanations with the founder memo and candidate queue. |

## Use this instead of adjacent repos when

| If the operating problem is... | Use this repo | Use the adjacent repo instead when... |
| --- | --- | --- |
| A workflow or function likely needs headcount | Yes | Use `founder-ai-workflow-roi-os` first if automation, outsourcing, or documentation may solve it. |
| Roles are vague and candidate evidence is inconsistent | Yes | Use an ATS only after the role, scorecard, and review cadence are clear. |
| Founder needs a weekly hiring decision packet | Yes | Use `founder-weekly-operating-review-agent` when hiring is only one part of the weekly operating packet. |
| The new hire needs onboarding after acceptance | No | Use the role outputs here as input to a 30-60-90 plan or onboarding tracker. |

## Non-technical starting point

If you are a founder and want the no-code version first, start with the matching kit in:
[Founder OS Adoption Kit](https://github.com/shubham1502-hue/founder-os-adoption-kit)

This repo is the deeper module. The adoption kit gives you the simple template, sample input, founder prompt, and sample output.

Start with the [Hiring Bottleneck Kit](https://github.com/shubham1502-hue/founder-os-adoption-kit/tree/main/starter-kits/hiring-bottleneck-kit).

## Founder quick read

| If you need to know... | Open this |
| --- | --- |
| Which roles should we hire now | outputs/role_priority_scorecard.csv |
| Which candidates should founder review | outputs/founder_candidate_review_queue.csv |
| Which candidates are strongest by role | outputs/candidate_scorecard.csv |
| Which candidates need trial projects | outputs/trial_project_queue.csv |
| Which reference checks need to happen | outputs/reference_check_queue.csv |
| What the founder should review this week | outputs/founder_hiring_memo.md |
| Why a role or candidate received a score | outputs/score_explanations.csv |

Fastest path:
1. Replace data/sample_roles.csv.
2. Replace data/sample_candidates.csv.
3. Edit config/company_profile.yml.
4. Run make run.
5. Open outputs/founder_hiring_memo.md.

What you are deciding:
- Which roles should be active searches
- Which roles should be automated, outsourced, delayed, merged, or redefined
- Which candidates should advance, reject, hold warm, or complete a trial project
- Which interview signals, references, and offer risks need owner action

## The founder problem

Founders often hire reactively. Role definitions are vague, scorecards are missing, interviews test vibes, and candidates are judged from scattered notes. This creates mis-hires, slow decisions, and unclear ownership.

This repo turns hiring chaos into a founder-ready talent pipeline operating system.

## What this repo does

- Scores role priority
- Recommends hire now versus delay, automate, outsource, or redefine
- Scores candidates by role fit, startup fit, execution, risk, and offer readiness
- Creates founder candidate review queue
- Builds interview loop recommendations
- Flags trial project needs
- Creates reference check queue
- Summarizes offer risks
- Generates 30-60-90 plans
- Creates founder hiring memo

## What a founder gets in 10 minutes

- Role priority scorecard
- Candidate scorecard
- Founder candidate review queue
- Interview loop plan
- Trial project queue
- Reference check queue
- Offer risk summary
- 30-60-90 plan
- Founder hiring memo

The sample outputs are included so visitors can inspect the operating review before replacing the data.

## Before and after

Before:
- Hiring decisions live in founder memory
- Role definitions are vague
- Interviews test vibes instead of signal
- Candidates are compared inconsistently
- Trial projects and references are ad hoc
- No weekly hiring operating review

After:
- Role priority scorecard
- Candidate scorecard
- Founder review queue
- Structured interview loop
- Trial project queue
- Reference check queue
- Offer risk summary
- Clear next actions and owners

## Who this is for

- Early-stage founders
- Founder's Office teams
- Startup operators
- BizOps operators
- RevOps operators
- Chief of Staff candidates
- Founding team candidates
- Hiring managers
- Startups hiring first operators, sales hires, CS hires, analysts, PMs, RevOps hires, or generalists

## Quick start

```bash
git clone https://github.com/shubham1502-hue/founder-hiring-talent-pipeline-os.git
cd founder-hiring-talent-pipeline-os
make install
make run
```

Then open outputs/founder_hiring_memo.md.

| Step | File or command | What to do |
| --- | --- | --- |
| 1 | data/sample_roles.csv | Replace with your open roles |
| 2 | data/sample_candidates.csv | Replace with your candidate pipeline |
| 3 | config/company_profile.yml | Edit hiring goals, startup-fit definition, disqualifiers, trial policy |
| 4 | make run | Generate scorecards, queues, memo, and review |
| 5 | outputs/founder_hiring_memo.md | Read this first |
| 6 | outputs/score_explanations.csv | Check why scores and recommendations were assigned |

## How to fork and use this for your company

1. Click Fork on GitHub.
2. Rename the repo if needed.
3. Replace data/sample_roles.csv with your open roles.
4. Replace data/sample_candidates.csv with your candidate pipeline.
5. Edit config/company_profile.yml.
6. Edit config/scoring_rules.yml if needed.
7. Run make run.
8. Review outputs/founder_hiring_memo.md first.
9. Review outputs/founder_candidate_review_queue.csv second.
10. Review outputs/interview_loop_plan.csv third.
11. Connect outputs to Google Sheets, Notion, Airtable, Ashby, Greenhouse, Lever, Workable, Linear, or your hiring tracker if relevant.

Non-technical path:
- Replace two CSVs
- Edit one YAML file
- Run one command
- Read one memo

## Standalone or integrated

Standalone:
Use this repo by itself if you only need to structure hiring priorities, candidates, interviews, trial projects, and reference checks.

Integrated:
Use this repo with the Founder OS ecosystem if you want hiring priorities to connect with AI workflow ROI, weekly operating review, founder priorities, and operating bottlenecks.

## Lifecycle handoff

Before:
- founder-ai-workflow-roi-os to decide whether a workflow needs hiring, automation, outsourcing, or should stay manual
- founder-weekly-operating-review-agent to surface team bottlenecks and hiring asks
- founder-os to define the operating system and gaps

This repo produces:
- Role priority scorecard
- Candidate scorecard
- Founder candidate review queue
- Interview loop plan
- Trial project queue
- Reference check queue
- Founder hiring memo

After:
- founder-weekly-operating-review-agent to roll hiring decisions into weekly review
- board-pack-investor-update-agent if hiring plan or org risks matter for investor narrative
- founder-os to update operating cadence after the hire joins

## Where this fits in the Founder OS

- Use [founder-ai-workflow-roi-os](https://github.com/shubham1502-hue/founder-ai-workflow-roi-os) before hiring when deciding whether to hire, automate, outsource, or keep manual.
- Use [founder-weekly-operating-review-agent](https://github.com/shubham1502-hue/founder-weekly-operating-review-agent) to surface hiring asks and team bottlenecks.
- Use founder-hiring-talent-pipeline-os to define roles, score candidates, structure interviews, run trial projects, and make founder hiring decisions.
- Use [board-pack-investor-update-agent](https://github.com/shubham1502-hue/board-pack-investor-update-agent) when hiring plan, leadership gaps, or operating capacity should appear in investor narrative.
- Use [founder-os](https://github.com/shubham1502-hue/founder-os) as the umbrella operating system.

Related repos:
- [ai-gtm-command-center](https://github.com/shubham1502-hue/ai-gtm-command-center)
- [founder-led-sales-call-os](https://github.com/shubham1502-hue/founder-led-sales-call-os)
- [founder-os-revenue-engine](https://github.com/shubham1502-hue/founder-os-revenue-engine)
- [founder-customer-onboarding-os](https://github.com/shubham1502-hue/founder-customer-onboarding-os)
- [founder-retention-expansion-os](https://github.com/shubham1502-hue/founder-retention-expansion-os)
- [founder-product-feedback-roadmap-os](https://github.com/shubham1502-hue/founder-product-feedback-roadmap-os)
- [revops-infrastructure-playbook](https://github.com/shubham1502-hue/revops-infrastructure-playbook)
- [startup-metrics-playbook](https://github.com/shubham1502-hue/startup-metrics-playbook)
- [founder-outreach-tracker](https://github.com/shubham1502-hue/founder-outreach-tracker)

## Input format

sample_roles.csv columns:
- role_id
- role_title
- function
- hiring_stage
- role_type
- urgency
- business_problem
- current_owner
- manual_hours_per_week
- revenue_or_operating_impact
- founder_time_impact
- automation_possible
- outsourcing_possible
- required_outcomes_90_days
- must_have_skills
- nice_to_have_skills
- startup_stage_fit_needed
- compensation_band
- location_preference
- reporting_manager
- hiring_risk
- notes

sample_candidates.csv columns:
- candidate_id
- candidate_name
- role_id
- current_stage
- source
- current_company_type
- years_experience
- relevant_experience
- proof_of_work
- startup_experience
- ownership_signal
- ambiguity_signal
- execution_signal
- analytical_signal
- communication_signal
- domain_fit
- tool_fit
- compensation_expectation
- notice_period_days
- location_fit
- availability
- interview_feedback
- trial_project_score
- reference_signal
- risk_flags
- founder_notes
- next_step

All included sample data is synthetic and fictionalized.

## Output files

Open outputs/founder_hiring_memo.md first.

| Output | Founder action |
| --- | --- |
| outputs/role_priority_scorecard.csv | Decide which roles to hire now, start searching for, define better, delay, automate, outsource, or merge |
| outputs/candidate_scorecard.csv | Compare candidates by fit, startup fit, execution, risk, offer readiness, and next action |
| outputs/founder_candidate_review_queue.csv | Review candidates needing founder or hiring manager judgment, risk checks, owners, and timing |
| outputs/interview_loop_plan.csv | Assign interview stages, interviewer roles, signals to test, exercises, pass signals, and red flags |
| outputs/trial_project_queue.csv | Send narrow trial projects with briefs, expected outputs, evaluation criteria, and due timing |
| outputs/reference_check_queue.csv | Run reference checks with questions, risks to validate, priority, and owner |
| outputs/offer_risk_summary.csv | Resolve compensation, notice period, location, risk flags, and offer action before offer |
| outputs/thirty_sixty_ninety_plan.csv | Set first 30, 60, and 90 day expectations by role |
| outputs/score_explanations.csv | Check score drivers, risk drivers, recommendation reasons, and next actions |
| outputs/founder_hiring_memo.md | Run the weekly founder hiring review |
| outputs/hiring_operating_review.md | Turn hiring decisions into owners, due dates, and tracker updates |

## How to trust the scores

The system is deterministic. It uses your CSV rows, config/company_profile.yml, and config/scoring_rules.yml. There is no hidden model, no paid API, and no LLM dependency.

| Score | Direction | Founder interpretation |
| --- | --- | --- |
| Role priority score | Higher means more urgent | 80 to 100 Hire now, 60 to 79 Start search, 40 to 59 Define better first, below 40 Delay or solve differently |
| Candidate fit score | Higher is better | Measures role fit, proof, ownership, execution, communication, and risk-adjusted fit |
| Startup fit score | Higher is better | Measures ambiguity tolerance, ownership, execution, and startup environment fit |
| Risk score | Higher means more risk | Flags compensation, notice period, location, low ownership, low ambiguity tolerance, or other risks |
| Offer readiness score | Higher is better | Indicates whether the candidate is close to offer-ready after interviews, references, and trial work |

Every score has a matching explanation in outputs/score_explanations.csv.

Interview, trial project, and reference recommendations are also rule-based:
- Interview loops come from the role function, role type, and startup-stage fit needed.
- Trial projects are recommended when practical evidence is missing, startup fit is unclear, domain fit is weak, or the decision is not obvious.
- Reference checks are prioritized for founder review, high-risk flags, senior roles, customer-facing roles, high compensation, and offer-track candidates.

Use the scores to force better evidence. Do not use them as automatic hiring decisions.

## Example founder workflow

- Monday: Review founder hiring memo
- Tuesday: Inspect role priority scorecard
- Wednesday: Review candidate queue
- Thursday: Assign interviews, trial projects, or reference checks
- Friday: make advance, reject, hold, or offer decisions

## Customization guide

Customize:
- hiring goals in config/company_profile.yml
- role types in data/sample_roles.csv
- startup-fit definition in config/company_profile.yml
- ownership signals in data/sample_candidates.csv
- disqualifiers in config/company_profile.yml
- scoring weights in config/scoring_rules.yml
- interview loop rules in src/founder_hiring_pipeline/interview.py
- trial project rules in src/founder_hiring_pipeline/trial_project.py
- reference check policy in config/company_profile.yml
- offer risk thresholds in config/company_profile.yml
- output format in src/founder_hiring_pipeline/reporting.py

## Why this matters

This is not an ATS. It is a founder operating system for deciding who to hire, how to evaluate them, and what evidence should drive the decision.

## Roadmap

- Google Sheets export
- Notion export
- Airtable export
- Ashby, Greenhouse, and Lever export
- Interview packet generator
- Role scorecard generator
- Structured reference check forms
- Trial project rubric builder
- 30-60-90 onboarding tracker
- Founder hiring dashboard
- Candidate outreach tracker integration

## Contributing

See CONTRIBUTING.md.

## License

MIT License. See LICENSE.

## Built by

Built by Shubham Singh, a founder-facing operator focused on RevOps, GTM systems, startup metrics, AI workflows, and operating systems for early-stage teams.
