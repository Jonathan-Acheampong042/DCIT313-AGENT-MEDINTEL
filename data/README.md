# Data provenance and licensing (Data and Evaluation Lead)

- Aggregate counts only. No patient-level or identifiable data.
- `data/raw/` and `data/processed/` are git-ignored; record source, licence and permission status here instead.
- If real data cannot be obtained, use clearly labelled simulated data and describe how it was generated.

| Source | Licence / permission | Status | Checked by / date |
| --- | --- | --- | --- |

## Simulated data (current, temporary)

We have not yet received a response to our data request, so development uses
`data/example/simulated_weekly_cases.csv`. **Every value in it is invented.**

- Recreate it with `python data/example/make_simulated_data.py` (fixed seed).
- 6 districts, 2 diseases, 156 weeks from 2023-01-02.
- Built-in assumptions: two rainy seasons, malaria follows rainfall by about 4 weeks,
  cholera is mostly zero with rare outbreaks, about 2% of counts are missing.
- Use it to build and test code only. Scores on it say nothing about real forecasting
  accuracy and must not be reported as findings.
- When real data arrives, replace it, update the schema if needed and record the change
  in `docs/decision_log.md`.

## Schema

One row is one disease, in one district, for one week.

| Column | Type | Allowed values | Required |
| --- | --- | --- | --- |
| `week_start` | date `YYYY-MM-DD` | a Monday | yes |
| `district` | text | official Greater Accra district names, one spelling each | yes |
| `disease` | text | `malaria`, `cholera` | yes |
| `cases` | whole number | 0 or more; blank = unknown | column yes, value may be blank |
| `rainfall_mm` | decimal | weekly total, 0 or more, or blank | no |
| `temp_mean_c` | decimal | weekly mean, or blank | no |
| `is_simulated` | true/false | `true` for invented data | yes |

## Malaria and cholera in the data

These are working expectations, to be checked against the real data.

| | Malaria | Cholera |
| --- | --- | --- |
| Counts | frequent, often large | often zero, small numbers |
| Pattern | seasonal | sudden outbreak bursts |
| Forecasting risk | missing seasonal peaks | a model that always predicts zero can look accurate |

Both are stored weekly. Report MAE separately for each disease, and for cholera also
check the outbreak weeks on their own.

## Data-quality rules

1. **Zero is not unknown.** `0` means zero cases were reported. A missing report is blank.
   Never fill blanks with 0.
2. **Missing values:** leave them blank in the data. Skip unknown targets when scoring and
   record how many were skipped.
3. **Missing weeks:** add the row with blank `cases`.
4. **Duplicates:** only one row per `week_start`, `district`, `disease`. Drop exact copies;
   if the counts differ, check the source and log the decision.
5. **District names:** map every spelling to one official name; reject unmatched names.
6. **Invalid values:** reject negative or fractional counts, unknown diseases and dates
   that are not Mondays.
7. **Simulated and real rows** are never mixed in one evaluation.