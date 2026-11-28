# SOCI architecture

```mermaid
flowchart TD
 A[Public company research] --> B[Master companies JSON]
 C[CanadaBuys source] --> D[Live tender snapshot]
 E[Reviewed contract records] --> F[Procurement awards JSON]
 B --> G[Shared intelligence core]
 G --> H[Insurance, Executive, Research, Map, Sales dashboards]
 B --> I[Company profile by stable ID]
 F --> I
 B --> J[Address review CSV]
 J --> K[Reviewed GeoJSON import]
 K --> H
 B --> L[Market monitoring workflow]
 L --> H
 D --> M[Procurement page]
 N[Roadmap JSON] --> O[Roadmap page]
 P[Static QA and browser tests] --> Q[GitHub Pages release]
```

## Data and execution boundaries
Static public GitHub Pages reads JSON and runs client-side JavaScript. The master company database is the authoritative identity list. Opportunity screening is provisional; evidence score and confidence are separate. Procurement links use stable IDs. No private CRM data or credentials belong in this repository. A future authenticated CRM requires separate storage and access controls.

## Automated workflows
- site-audit.yml: schema validation, relative links, navigation, JS syntax and scoring regression tests on pushes and pull requests.
- browser-test.yml: pinned Playwright container, local HTTP server, desktop/mobile smoke checks; external network blocked during smoke tests.
- live-tenders.yml: scheduled CanadaBuys collection via scripts/update_tenders.py; expiry filtering; verify source coverage and freshness.
- market-monitor.yml: scheduled snapshots via scripts/monitor_market.py; rolling change history; first successful run and deployment propagation still require confirmation.
- External contact research automation: updates master company records; coordinate concurrent writes and validate changes before publishing.

## Manual workflows
Address candidates are exported using scripts/geocode_worklist.py; approved geocoder and human review precede GeoJSON import. See DATA-DICTIONARY.md and RESEARCH-STANDARDS.md. Roadmap statuses are maintained in ROADMAP.md and data/roadmap.json.

## Known limitations
Public static site has no authentication. Browser smoke tests are not full visual or interaction coverage. Scheduled token-authenticated commits may not trigger Pages builds; verify publication. No verified coordinates or confirmed insurance policies are inferred.
