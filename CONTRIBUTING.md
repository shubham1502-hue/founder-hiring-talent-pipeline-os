# Contributing

Contributions are welcome if they make the repo more useful for early-stage founders and operators.

## Good contributions

- Clearer founder-facing documentation
- Better synthetic sample data
- Deterministic scoring improvements
- More focused tests
- Export helpers that do not require paid APIs
- Templates for scorecards, trial projects, references, or 30-60-90 plans

## Contribution rules

- Do not add emojis.
- Do not add em dash characters.
- Do not add private company or candidate data.
- Do not add fake production claims.
- Do not require a paid API for the base workflow.
- Keep the system usable with CSV and YAML inputs.

## Local setup

```bash
make install
make run
make test
```

## Pull request checklist

- Tests pass.
- README remains founder-facing.
- Sample data is synthetic and fictionalized.
- New outputs tell a founder what action to take next.
- Scoring remains explainable.
