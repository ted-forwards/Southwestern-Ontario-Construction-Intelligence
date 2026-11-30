# SOCI – BFL development roadmap

Who should I contact? Why should I contact them? What insurance opportunities should I discuss?

Historical baseline counts are not a fresh audit. Pending review does not mean absent. Implemented roadmap page awaits browser verification. Release durations are indicative, not commitments. Private CRM must use authenticated infrastructure.

## 1. Website stabilization and quality assurance (Critical)

- [ ] 1.1 Conduct live desktop browser review of all eight existing pages
- [ ] 1.2 Test mobile layouts, navigation and responsive tables — in progress: Desktop and mobile smoke tests passed; visual layout and responsive table review outstanding.
- [ ] 1.3 Test every search, filter, export and company profile link — in progress: Added browser checks for territory CSV download and company print action in 95bbeed; broader interaction coverage remains.
- [x] 1.4 Review GitHub Actions results and resolve errors — implemented: Latest pre-change main 86c881c passed browser 46448127236, static QA 46448127284 and Pages 46448126962; previous hardcoded count failure resolved.
- [ ] 1.5 Confirm consistent scoring methodologies — in progress: Five pages share exposure classification; evidence rankings remain explicitly distinct from provisional opportunity screening. Regression tests added.
- [x] 1.6 Consolidate duplicated JavaScript into shared modules — implemented: Shared intelligence-core.js now used by five pages; static QA passed on earlier four-page refactor; final runtime verification tracked separately.
- [x] 1.7 Add automated browser-based functional tests — implemented: Playwright desktop/mobile smoke workflow passed run 46202156525; broader interaction coverage remains task 1.3.
- [ ] 1.8 Review performance, accessibility and error handling

## 2. Company database quality (Critical)

- [x] 2.1 Audit all 597 records against a standardized schema — implemented: Audited 597 records against required field types, IDs, score sums and coordinate pairing; no issues in initial audit.
- [ ] 2.2 Identify duplicates, alternate names and subsidiaries — in progress: No exact normalized duplicate names or IDs; shared Sierra domain identified for corporate review.
- [ ] 2.3 Standardize names, industries and municipality labels
- [ ] 2.4 Distinguish headquarters, branches and operating locations
- [ ] 2.5 Validate websites and business telephone numbers — in progress: 321 populated phone fields passed digit-count checks; 65 websites passed basic HTTP domain syntax checks. Live ownership and reachability unverified.
- [ ] 2.6 Introduce field-level sources and verification dates — in progress: RESEARCH-STANDARDS.md defines field-level provenance and dates; migration and actual verification outstanding.
- [ ] 2.7 Implement automated database quality checks before updates — in progress: Expanded validator and CI integration committed; pre-update enforcement and execution verification outstanding.
- [x] 2.8 Create data dictionary and maintenance guide — implemented: DATA-DICTIONARY.md documents observed schema and maintenance procedure.

## 3. Decision-maker and contact intelligence (Critical)

- [x] 3.1 Prioritize the 224 previously identified prospects — implemented: Recalculated all 597 records using shared functions: 224 priority prospects, all with incomplete research; priority research queue exists.
- [ ] 3.2 Identify publicly listed owners, presidents and CEOs
- [ ] 3.3 Identify publicly listed CFOs, controllers and financial decision-makers
- [ ] 3.4 Identify fleet, operations and risk management contacts
- [ ] 3.5 Research missing official websites and business telephone numbers
- [ ] 3.6 Record public business contact channels and professional profile links
- [ ] 3.7 Assign verification status, source and last-reviewed date
- [ ] 3.8 Create decision-maker research queue and track completion — in progress: Daily queue generator and schedule added; individual role completion tracking outstanding.

## 4. Geographic intelligence and geocoding (High)

- [ ] 4.1 Standardize and validate 199 previously recorded street addresses — in progress: 199 recorded addresses exported with whitespace normalization to data/address-review.csv; factual validation outstanding.
- [ ] 4.2 Research 326 previously identified broad or unverified locations
- [ ] 4.3 Select geocoding service with appropriate usage rights
- [ ] 4.4 Build reusable Python geocoding workflow with caching — in progress: Reviewed coordinate import now merges existing features and atomically replaces output; provider and cache still outstanding.
- [ ] 4.5 Record match accuracy, source and verification status
- [ ] 4.6 Generate verified business location GeoJSON
- [ ] 4.7 Implement marker clustering and synchronized filters
- [ ] 4.8 Add downloadable GIS datasets for ArcGIS Pro and other tools

## 5. Sales territory analysis (High)

- [ ] 5.1 Create proposed southwestern Ontario sales territory boundaries — in progress: Eleven proposed locality groups defined; spatial boundary polygons not yet created.
- [ ] 5.2 Assign verified companies to territories spatially
- [x] 5.3 Calculate total and priority prospects per territory — implemented: Territory dashboard computes total and priority counts; desktop/mobile territory smoke test passed run 46204260722.
- [ ] 5.4 Identify underserved markets and research gaps — in progress: Missing contact routes and unassigned records shown; market coverage cannot be inferred from database counts alone.
- [ ] 5.5 Build industry-specific concentration maps
- [ ] 5.6 Create insurance opportunity heatmaps with appropriate aggregation
- [ ] 5.7 Develop territory prospect lists and management reports — in progress: Territory CSV filename, header, row count and selected territory assertions added in 95bbeed; execution pending.
- [x] 5.8 Add territory filters to Executive and Insurance dashboards — implemented: Insurance and Executive territory filter browser tests passed run 46204485254.

## 6. Procurement intelligence expansion (High)

- [ ] 6.1 Assess feasibility of 30–50 Ontario procurement sources — in progress: 41 candidates inventoried; official procurement landing pages confirmed for London, Elgin, Middlesex and Oxford. Automated access and licensing pending.
- [ ] 6.2 Evaluate ProcureData API access, licensing and coverage
- [x] 6.3 Verify CanadaBuys automated collection — implemented: Published CanadaBuys snapshot 2026-11-29T00:17:47Z contains 58 notices from 925 source rows and new collector health metrics. Licence review remains separate.
- [ ] 6.4 Integrate accessible municipal and regional feeds
- [ ] 6.5 Standardize tender IDs, buyers, categories, locations and closing dates — in progress: Federal collector emits standardized IDs, buyer, category, region, closing date, source and status; multi-source schema pending.
- [ ] 6.6 Separate open tenders, submitted bids, awards and cancellations — in progress: Open notices separated from historical bids and awards; cancellations not yet collected.
- [ ] 6.7 Implement deduplication, expiry checks and source validation — in progress: Successful snapshot contains 58 notices, zero duplicates and zero invalid URLs; conflict and malformed input regression fixtures still needed.
- [x] 6.8 Add source health and freshness indicators — implemented: Published snapshot contains sourceRows, published, duplicates and invalidUrls; dashboard displays health and 48-hour freshness warning. Prior browser QA passed 46205727638.

## 7. Contract award intelligence (High)

- [ ] 7.1 Reverify existing linked procurement records
- [ ] 7.2 Research additional municipal construction awards
- [ ] 7.3 Capture successful contractors and public contract values
- [ ] 7.4 Record project locations, award dates and expected duration where available
- [ ] 7.5 Match contractors to master IDs with reviewed rules
- [ ] 7.6 Identify new contractors for database expansion
- [ ] 7.7 Flag potential project insurance and surety discussions
- [ ] 7.8 Create recent award dashboard and change feed

## 8. Insurance opportunity intelligence (High)

- [x] 8.1 Develop detailed industry insurance exposure profiles — implemented: Insurance discovery guide expanded to 25 industry profiles; 17 supplemental profiles structured as JSON. All are hypotheses, not verified exposures.
- [ ] 8.2 Separate inferred exposures from documented company evidence
- [ ] 8.3 Identify documented fleet, equipment and machinery indicators
- [ ] 8.4 Identify potential bonding requirements from public tender documents
- [ ] 8.5 Develop environmental and pollution exposure indicators
- [ ] 8.6 Identify potential builder’s risk and installation discussions
- [x] 8.7 Create company-specific cross-selling matrices — implemented: Four conditional cross-selling combinations implemented in company profiles; browser and static QA passed 46204943114 and 46204943178. Human relevance review remains necessary.
- [x] 8.8 Develop practical insurance discovery questions — implemented: INSURANCE-DISCOVERY.md provides practical industry-specific questions and evidence rules.

## 9. Advanced prospect scoring (High)

- [x] 9.1 Review provisional 100-point screening methodology — implemented: SCORING-REVIEW.md audits existing heuristic and distribution across all 597 records.
- [ ] 9.2 Separate opportunity, confidence and contact readiness — in progress: Parallel candidate model separates opportunity signals, evidence completeness and contact route; confidence calibration pending.
- [ ] 9.3 Introduce defensible size and workforce indicators
- [ ] 9.4 Incorporate verified awards and procurement activity — in progress: Candidate model distinguishes verified awards from recorded procurement; no verified awards currently available.
- [x] 9.5 Separate missing evidence from confirmed negative indicators — implemented: Candidate scoring explicitly distinguishes missing project evidence; regression tests passed QA 46204829512. Production ranking unchanged.
- [ ] 9.6 Reduce bias toward industries with more inferred categories — in progress: Candidate sector inference capped equally at 20; 573 records score 20, 23 score 30, one scores zero. Calibration pending.
- [ ] 9.7 Rebuild Top 100 rankings with revised methodology
- [ ] 9.8 Document score changes and outcome-based calibration — in progress: Full experimental snapshot published; outcome calibration remains outstanding.

## 10. Market expansion and competitive intelligence (Medium)

- [ ] 10.1 Identify additional companies through permitted public sources
- [ ] 10.2 Expand toward 1,000 researched companies — in progress: Main master database contains 628 companies on November 30; research completeness remains outstanding.
- [ ] 10.3 Research associations and contractor directories
- [ ] 10.4 Identify parents, acquisitions and corporate relationships
- [ ] 10.5 Analyze regional industry concentrations
- [ ] 10.6 Research major infrastructure and development projects
- [ ] 10.7 Identify documented expansion and investment activity
- [ ] 10.8 Develop sector-level market summaries

## 11. Market monitoring and automation (High)

- [x] 11.1 Execute and verify first monitoring workflow — implemented: Monitoring run 46204007944 succeeded; data/monitoring.json confirmed published.
- [x] 11.2 Establish reliable daily snapshot baseline — implemented: Initial baseline dated 2026-11-28 published with 597 companies, 325 routes and 199 addresses; ongoing cadence still requires observation.
- [x] 11.3 Validate change detection and retention rules — implemented: QA run 46448127284 passed site-audit workflow including test_monitor.py baseline, changes and 90-day retention regression; published November 29 snapshot confirms two daily baselines.
- [ ] 11.4 Track new contacts and verified research improvements — in progress: Monitoring snapshot tracks contact-route totals and research dates (337 routes, zero research dates on November 29); field-level verified contact changes still need validation.
- [ ] 11.5 Track new awards and procurement changes
- [ ] 11.6 Add opportunity ranking change detection
- [ ] 11.7 Implement failure notifications and freshness warnings
- [ ] 11.8 Build historical research productivity and growth dashboard

## 12. Executive reporting (High)

- [ ] 12.1 Generate automated weekly executive report — in progress: Weekly generator, schedule and initial snapshot committed; scheduled execution and publication pending.
- [ ] 12.2 Include new companies and researched contacts
- [ ] 12.3 Include significant procurement and award developments
- [ ] 12.4 Summarize priority ranking changes
- [ ] 12.5 Report regional and industry research progress — in progress: Initial city and industry counts included; historical progress requires monitoring.
- [ ] 12.6 Generate downloadable PDF and CSV reports — in progress: CSV baseline downloadable; dedicated PDF report not yet generated.
- [ ] 12.7 Add monthly and quarterly trends
- [ ] 12.8 Establish authorized delivery and distribution controls

## 13. Sales enablement tools (High)

- [ ] 13.1 Build standardized downloadable company briefs — in progress: Print button invocation regression added in 95bbeed; actual PDF layout review remains outstanding.
- [x] 13.2 Develop daily recommended prospect research list — implemented: November 29 decision-maker queue snapshot published with 224 companies; latest browser smoke run 46448127236 passed Research Centre. Individual role completion remains task 3.8.
- [ ] 13.3 Create tailored introductory call preparation guides — in progress: Introductory call guidance exists; explicit browser assertions for guidance and suggested-role disclaimer added in 95bbeed; execution pending.
- [x] 13.4 Generate company-specific insurance discovery questionnaires — implemented: Company profile sector-based discovery questions implemented; latest browser and static QA passed run 46203784260 and 46203784276; question relevance remains subject to human review.
- [x] 13.5 Develop industry-specific outreach templates — implemented: USER-GUIDE.md includes eight sector-specific role, reason and discovery templates plus call and written introductions; human review and lawful outreach required. Commit 76b47f2.
- [x] 13.6 Create pre-meeting research checklist — implemented: USER-GUIDE.md includes practical pre-meeting checklist.
- [x] 13.7 Add shortlisted prospect comparison tool — implemented: Three-company comparison tool and desktop/mobile selection smoke tests passed run 46203681296.
- [x] 13.8 Include CASL guidance and human outreach review — implemented: Insurance outreach drafts require human review and lawful outreach basis; USER-GUIDE.md and GOVERNANCE.md document CASL and privacy safeguards.

## 14. Private CRM and sales management (Future / secure environment)

- [ ] 14.1 Select authenticated application and secure database architecture
- [ ] 14.2 Define roles, permissions and territory access
- [ ] 14.3 Implement authorized prospect assignment
- [ ] 14.4 Build private contact and communication history
- [ ] 14.5 Implement follow-up scheduling and renewal tracking
- [ ] 14.6 Create sales pipeline and opportunity management
- [ ] 14.7 Build secure CRM imports and exports
- [ ] 14.8 Implement audit logs, backups and privacy controls

## 15. Platform governance and documentation (High)

- [x] 15.1 Create permanent Development Roadmap website tab — implemented: Roadmap page and consistent navigation committed; static audit passed.
- [x] 15.2 Publish detailed architecture diagram — implemented: ARCHITECTURE.md includes Mermaid system diagram and data boundaries.
- [x] 15.3 Document automated data collection workflows — implemented: ARCHITECTURE.md documents current automated workflows and known limitations.
- [x] 15.4 Maintain procurement and research source registry — implemented: SOURCE-REGISTRY.md and data/procurement-sources.json establish maintained registry structure; individual source assessment tracked separately.
- [ ] 15.5 Establish licensing, privacy and retention policies — in progress: GOVERNANCE.md proposes privacy, licence and retention policy; organizational approval pending.
- [ ] 15.6 Secure API credentials and review repository exposure
- [x] 15.7 Create representative user guide — implemented: USER-GUIDE.md documents representative workflow and interpretation.
- [x] 15.8 Establish maintenance, testing and release process — implemented: GOVERNANCE.md documents maintenance, testing, release and rollback procedure.

## Implementation releases

1. Stabilization and governance — 1–2 weeks
2. High-value prospect research — 2–4 weeks
3. Geographic intelligence — 2–4 weeks
4. Procurement intelligence — 3–6 weeks
5. Automated business intelligence — 2–4 weeks
6. Private sales platform — 4–8 weeks

## Immediate work package

1. Audit latest GitHub Actions results
2. Resolve outstanding website functionality issues
3. Publish 120-task roadmap
4. Consolidate shared scoring and research functions
5. Build standardized company intelligence profiles
6. Build automated address geocoding workflow
7. Establish first market monitoring baseline
8. Focus automated research on priority decision-makers
9. Expand municipal procurement integration
10. Generate first weekly executive report

## Performance targets

| Metric | Historical baseline | Target |
|---|---:|---:|
| Company database | 597 | 1000 |
| Recorded contact routes | 325 | 900 |
| Recorded street addresses | 199 | 850 |
| Verified geocoded locations | 0 | 800 |
| Linked procurement records | 23 | 500 |
| Researched decision-makers | Not audited | 500 |
| Procurement sources assessed | Not audited | 50 |
| Reliable automated procurement sources | Not audited | 15 |
| Industry insurance profiles | Not audited | 25 |
| Fully researched priority prospects | Not audited | 100 |

Additional targets: daily database updates; weekly executive reports; zero duplicate IDs; 100% automated test pass rate.

## Future architecture

- Market Intelligence: executive, analytics, directory, map, major projects.
- Business Development: command centre, priority prospects, insurance, company profiles, territories.
- Research & Monitoring: research centre, tenders, awards, monitoring, data quality.
- Private Sales Workspace: assigned prospects, contact history, follow-ups, renewals, pipeline. Never store confidential client data in public GitHub Pages.

## Company profile requirements

Separate opportunity, confidence and contact readiness; documented decision-makers, ownership, locations, awards, workforce and equipment evidence; source and verification history; tailored insurance discovery questions. Inferred exposures are hypotheses, not confirmed policies or underwriting advice.
