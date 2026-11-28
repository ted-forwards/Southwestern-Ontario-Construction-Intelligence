# Research evidence standards

For each researched field record the company ID, field name, observed value, public source URL, observation date (ISO YYYY-MM-DD), verification status (unverified, source observed, corroborated, conflicting), and a concise note. Never assign a historical verification date without evidence. Prefer official company sites and public procurement records; association directories are secondary evidence. Preserve conflicting observations rather than silently overwriting them. Record public business contacts only; do not infer private emails or phone numbers. Contact information is not consent to outreach.

## Contact audit
Initial snapshot: 597 companies, 321 populated telephone fields with plausible North American digit counts, 65 populated website fields, 199 recorded addresses, 41 structured contact evidence records, zero recorded lastResearchDate values. Syntax is not proof of ownership or current operation. Shared domains require manual corporate relationship review.

## Address review
data/address-review.csv is a point-in-time worklist, not a verified location dataset. Use an approved geocoder, retain source and match accuracy, manually review ambiguous results and import only verified matches using scripts/geocode_worklist.py. Preserve the master IDs. Never use city centroids as verified business points.
