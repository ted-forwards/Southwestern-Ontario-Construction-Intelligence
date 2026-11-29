# Prospect scoring review

Baseline: 597 master records, reviewed 2026-11-28.

Current screening = inferred coverage breadth (10 points each, capped at 60) + recorded award (25) or bid (15) + workforce score present (15). This is a screening heuristic, not a probability of conversion or insurance need.

## Observed distribution
```json
{
  "breadth": {
    "0": 1,
    "1": 6,
    "2": 43,
    "3": 95,
    "4": 186,
    "5": 266
  },
  "workforce": 2,
  "confidence": {
    "Provisional": 597
  },
  "scores": {
    "0": 1,
    "10": 6,
    "20": 43,
    "30": 94,
    "40": 185,
    "45": 1,
    "50": 244,
    "55": 1,
    "65": 19,
    "75": 2,
    "90": 1
  }
}
```

## Findings
- Coverage breadth rewards sector labels rather than independently documented exposure. Industries with fewer categories can be unfairly ranked lower.
- Recorded awards and bids are not necessarily verified; do not equate them with current projects.
- Workforce score presence does not establish employee count or scale.
- Missing evidence is unknown, not a confirmed negative.
- All confidence labels must be interpreted separately from screening; recorded contact route does not prove decision-maker access.

## Proposed revision
Maintain current ranking until a parallel candidate model is tested. Candidate model should report opportunity signals, evidence confidence, contact readiness separately. Cap sector inference, distinguish verified project evidence from unverified records, use dated documented size indicators and expose missing fields. Compare ranking changes by industry and territory, manually review a stratified sample, and obtain representative feedback before promotion. Never fabricate outcomes or claim calibration without observed results.
