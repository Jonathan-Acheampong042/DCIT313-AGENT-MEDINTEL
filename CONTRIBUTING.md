# Contributing

1. Never commit secrets, real patient data or raw datasets (`data/raw/`, `data/processed/` are git-ignored).
2. Never evaluate on training data. Freeze the test set before final tuning and record any change in `docs/decision_log.md`.
3. Never fabricate citations, results, interviews or data. Label simulated data.
4. Log AI use in `ai_use_log.md` and verify everything.
5. Everyone must be able to explain their own work (individual viva).

## Git
- `main` stays runnable. Work on branches (`feat/...`, `docs/...`), open a PR, get one teammate's review, then merge.
- Update `docs/weekly_log.md` weekly.
