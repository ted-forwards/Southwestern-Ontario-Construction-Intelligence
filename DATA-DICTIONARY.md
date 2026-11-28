# Company data dictionary and maintenance guide

Master: data/companies.json. One record per stable company ID. Do not infer verification from populated fields. Unknown strings and null values are permitted for research gaps.

| Fields | Type | Meaning |
|---|---|---|
| id | string | Stable SOCI identifier; unique, never reuse |
| rank | integer | Legacy ordering, not a validated opportunity ranking |
| name, city, sector | string | Recorded company identity, locality and industry; city may be broad |
| contact, owner | string | Public business contact or ownership research; verify before use |
| phone, website | string | Recorded business routes; not permission to contact |
| features, why | string | Research notes and proposed sales rationale |
| source, additionalSource, websiteSource, addressSource | string | Recorded provenance; optional except source |
| address, addressNote | string, optional | Recorded address and caveats |
| tier, confidence, researchStatus | string | Existing screening labels and research status |
| revenue, value | string | Scenario or research text, not verified financial statements |
| score | integer 0–100 | Existing evidence score |
| scoreBreakdown | object | Numeric procurement, equipment, workforce, insurance, surety, growth and geography components; sum equals score |
| potentialExposure | string | Inferred insurance topics, not confirmed coverage |
| procurementStatus | string | Recorded procurement status, may be unverified |
| employeeEvidence | string | Recorded workforce evidence text |
| fleetSize | null or nonnegative integer | Documented fleet count; null means unknown |
| latitude, longitude | null or number | Paired coordinates; null means not geocoded |
| contactEvidence | object, optional | Recorded phone, address, city, website, source and status |
| contactEvidenceHistory | array, optional | Prior research evidence |
| lastResearchDate | ISO date string, optional | Actual research date; never backfill by guessing |

## Maintenance
Fetch latest master before editing; preserve stable IDs and unknown fields. Record public sources and actual verification dates. Never commit private CRM data, credentials or inferred personal contact details. Run python scripts/validate_database.py and python scripts/audit_site.py before committing. Review diffs, preserve backups through Git history, and inspect CI results. Coordinate concurrent research writes. Revert erroneous changes through a reviewed commit. Schema validation checks structure, not factual accuracy.
