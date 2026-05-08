# How To Fork And Use

This guide is for non-technical founders and operators.

## Step 1: Fork the repo

Click Fork on GitHub. You can keep the repo name or rename it for your company.

## Step 2: Replace the sample data

Replace:
- data/sample_roles.csv with your open roles and possible future roles
- data/sample_candidates.csv with your candidate pipeline

Keep the column names the same. You can delete the synthetic rows after you paste in your own data.

## Step 3: Edit the company config

Open config/company_profile.yml and update:
- company_name
- stage
- team_size
- current_hiring_goals
- startup_fit_definition
- ownership_signal_definition
- disqualifying_signals
- trial_project_policy
- reference_check_policy

This is the main file most founders should edit.

## Step 4: Adjust scoring only if needed

Open config/scoring_rules.yml if you want to change scoring weights.

For example, increase ownership_signal if ownership matters more than logos, or increase compensation_fit if budget is tight.

## Step 5: Run the system

```bash
make install
make run
```

## Step 6: Read the outputs in order

1. outputs/founder_hiring_memo.md
2. outputs/role_priority_scorecard.csv
3. outputs/founder_candidate_review_queue.csv
4. outputs/trial_project_queue.csv
5. outputs/reference_check_queue.csv
6. outputs/score_explanations.csv

## Step 7: Use it in your weekly hiring review

Bring the memo to your hiring review and make four decisions:
- Which roles are active now
- Which roles should be delayed, automated, outsourced, merged, or redefined
- Which candidates advance, reject, hold warm, or trial project
- Which references, interviews, and offer risks need owners
