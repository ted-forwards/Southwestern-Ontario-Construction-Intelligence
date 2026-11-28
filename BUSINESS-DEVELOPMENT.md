# Business Development Intelligence

## Purpose
Answer who to contact, why to contact them, and what insurance topics to discuss.

## Screening methodology
- Evidence score: existing master database score, not a probability of conversion.
- Coverage breadth: count of distinct sector-inferred coverage categories, excluding Needs research. No premium or likelihood estimate.
- Confidence: existing recorded confidence label; not upgraded by inference.
- Contact route: recorded phone or HTTP(S) website, not verification or permission to contact.
- Procurement: exact company ID join to historical tender evidence; submitted bids are not awards. No fuzzy matches or independent verification implied.
- Outreach: draft only; confirm recipient role, facts, lawful outreach basis and applicable CASL requirements before sending.

## Next work
1. Verify browser behavior and automated checks.
2. Reverify procurement sources and add dated evidence.
3. Research decision-maker roles and business contact channels.
4. Build independent opportunity scoring with documented weights and missing-data handling.
5. Implement private authenticated sales workspace outside public static data. Store renewal dates, contact history, assignments and notes only in access-controlled storage. Never commit private CRM data or credentials to public GitHub Pages.
6. Evaluate scoring against actual outcomes before interpreting as predictive.

## Screening v1
Opportunity score = min(60, 10 × inferred coverage count) + procurement (25 recorded award, 15 recorded bid, otherwise 0) + 15 if recorded workforce score is positive. Missing indicators score zero, not proof of absence. Weights are provisional and procurement/workforce evidence may be unverified. Research completeness counts phone, website, address, contact text, contact source and last research date (0–6); not accuracy. City filter uses recorded labels, not geocoded territories. Existing evidence score and confidence remain unchanged.
