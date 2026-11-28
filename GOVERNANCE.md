# Data governance and release policy

## Public data boundary
Treat all GitHub Pages content and repository history as public unless access is independently confirmed. Store only permitted public business information. No private sales notes, personal contact details, credentials, policy documents or confidential client information. Public availability is not blanket permission for bulk reuse.

## Source approval
Record licence, permitted purpose, collection method, attribution, retention and access limits before automating a source. Escalate unclear terms for legal review. Follow organizational privacy and CASL requirements. Remove or correct inaccurate data through a documented review process.

## Retention
Monitoring history currently retains 90 days. Review public business records at least annually; flag stale records rather than assigning invented dates. Review backups and Git history separately; deleting a current file does not erase history. Private CRM retention requires a separate approved policy.

## Release process
1. Work in bounded commits; preserve stable IDs and avoid concurrent master writes.
2. Validate database schema and source evidence.
3. Run static QA, scoring regression and desktop/mobile browser tests.
4. Review changes and confirm Pages deployment.
5. Update roadmap status with evidence; do not mark unverified features complete.
6. Roll back faulty changes using a reviewed revert commit; preserve audit history.
7. Review workflow failures and freshness regularly.

This is a proposed operational policy, not legal approval or proof that all sources are licensed.
