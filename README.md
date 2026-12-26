# MedIntel

Malaria and cholera outbreak prediction and hospital preparedness decision-support agent for Greater Accra, Ghana.
DCIT 313, University of Ghana, Semester 1 2026/2027. Route B: Predictive Decision-Support Agent.

**Research question:** Does an AI-based predictive decision-support agent forecast malaria and cholera cases in Greater Accra more accurately than a historical-average baseline? (Metric: MAE on a held-out set.)

## Setup
```bash
python -m venv .venv && source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

## Layout (from handbook section 6.3)
| Path | Purpose |
| --- | --- |
| `src/` | Agent, policy, evaluation code |
| `tests/` | At least 5 automated tests |
| `evaluation/` | Frozen case IDs, metrics, scripts |
| `results/` | Tables, figures, failure logs |
| `data/` | `README.md` for provenance and licence; raw data is git-ignored |
| `docs/` | Proposal, architecture, data sheet, system card, logs |
| `ai_use_log.md` | AI tool use and how it was verified |

## Team
| Member | ID | Role | Owns |
| --- | --- | --- | --- |
| Abigail Egyiriba Koomson | 22373800 | Research and Documentation Lead | `docs/`, literature, report |
| Acheampong Jonathan | 22404354 | Problem and Ethics Lead | ethics and permissions, system card |
| Samuel Lopez Asumani | 22387759 | AI Agent Design Lead | agent spec, policy, architecture |
| Sakyi Bernard Agyei | 22395958 | Programming and Testing Lead | `src/`, `tests/` |
| Michael Manteete | 22382388 | Data and Evaluation Lead | `data/`, `evaluation/`, `results/` |

See `CONTRIBUTING.md` for rules and `docs/milestones.md` for deadlines.
