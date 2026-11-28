# Procurement and research source registry

The initial inventory in data/procurement-sources.json contains 41 candidate sources: CanadaBuys, ProcureData and 39 municipal authorities. Municipal entries are discovery targets, not verified endpoints.

For each source record official landing URL, platform, access method, authentication, licence/terms, permitted reuse, rate limits, fields, geographic coverage, update cadence, test date, result and failure reason. Only approved sources may enter production. Do not bypass authentication, CAPTCHA or access restrictions. Store credentials in GitHub Actions secrets, never JSON or HTML.

## Feasibility rubric
- A: documented API or open data feed, reuse permitted, tested.
- B: public structured feed, permission and stability confirmed.
- C: manual review only or unclear reuse rights.
- D: restricted or unsuitable.
- Pending: not yet assessed.

CanadaBuys collector exists; successful scheduled collection and applicable reuse terms still need confirmation. ProcureData requires a valid credential, licence review and coverage test. No municipal endpoint is claimed verified yet.

Company research sources are recorded in master company source, addressSource, websiteSource and contactEvidence fields; see RESEARCH-STANDARDS.md. Record source-specific reuse constraints before automated collection.
