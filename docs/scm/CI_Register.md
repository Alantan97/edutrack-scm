# Configuration Item (CI) Register – EduTrack

**Maintained by:** Configuration Manager
**Last updated:** 2026-12-18

## ID Convention

`EDU-<TYPE>-<NNN>`

| TYPE | Meaning |
|---|---|
| SRS | Software Requirements Specification |
| DES | Design document / diagram |
| SRC | Source code |
| CFG | Configuration file |
| DB | Database script |
| TC | Test document / test code |
| PIP | CI/CD pipeline |
| REL | Release document |

**Version:** `MAJOR.MINOR` for documents, matching the release version for code (e.g. `1.0`).
**Status values:** Planned → Draft → Under Review → Approved (Baselined) → Changed (CR-xxx)

## Register

| CI ID | Configuration Item | File Path | Type | Owner (Role) | Version | Baseline | Status |
|---|---|---|---|---|---|---|---|
| EDU-SRS-001 | Software Requirements Specification | `docs/requirements/SRS.pdf` | Requirement | Project Manager | 1.1 | v1.1.0 | Approved (Baselined) |
| EDU-DES-001 | System Architecture Diagram | `docs/design/architecture.png` | Design | System Architect | 1.0 | v1.0.0-des | Approved (Baselined) |
| EDU-DES-002 | Entity Relationship Diagram (ERD) | `docs/design/erd.png` | Design | System Architect | 1.0 | v1.0.0-des | Approved (Baselined) |
| EDU-DES-003 | UML Use Case Diagram | `docs/design/use_case.png` | Design | System Architect | 1.0 | v1.0.0-des | Approved (Baselined) |
| EDU-DES-004 | Software Design Document (SDD) | `docs/design/SDD.pdf` | Design | System Architect | 1.0 | v1.0.0-des | Approved (Baselined) |
| EDU-SRC-001 | Login / Authentication Module | `src/login.py` | Source Code | Lead Developer | 1.1 | v1.1.0 | Approved (Baselined) |
| EDU-SRC-002 | Student Portfolio Module | `src/portfolio.py` | Source Code | Lead Developer | 1.2 | v1.1.0 | Approved (Baselined) |
| EDU-CFG-001 | Application Configuration | `config/app_config.json` | Configuration | Configuration Manager | 1.2 | v1.1.0 | Approved (Baselined) |
| EDU-DB-001 | Database Schema Script | `database/schema.sql` | Database | System Architect | 1.1 | v1.1.0 | Approved (Baselined) |
| EDU-TC-001 | Test Case Document | `docs/test/TestCases.pdf` | Test | QA Lead | 1.0 | v1.0.0-prod | Approved (Baselined) |
| EDU-TC-002 | Automated Tests (login, portfolio export) | `tests/test_login.py`, `tests/test_portfolio_export.py` | Test | QA Lead | 1.1 | v1.1.0 | Approved (Baselined) |
| EDU-PIP-001 | CI/CD Workflow | `.github/workflows/ci.yml` | Configuration | QA Lead | 1.0 | v1.0.0-prod | Approved (Baselined) |
| EDU-REL-001 | Release Notes | `release/RELEASE_NOTES.md` | Release | Configuration Manager | 1.1 | v1.1.0 | Approved (Baselined) |

## Change History

| Date | CI ID | Change | Version | Related CR | Updated by |
|---|---|---|---|---|---|
| 2026-12-05 | All | Register created | – | – | Configuration Manager |
| 2026-12-15 | EDU-SRS-001 | Approved for Requirement Baseline | 1.0 | – | Configuration Manager |
| 2026-12-15 | EDU-DES-001 to 004 | Approved for Design Baseline | 1.0 | – | Configuration Manager |
| 2026-12-16 | EDU-SRC, CFG, DB, TC, PIP, REL | Approved for Product Baseline | 1.0 | – | Configuration Manager |
| 2026-12-17 | EDU-SRC-001 | Account now locks after 5 failed attempts (commit 93637c7, PR #51) | 1.1 | CR-001 | Lead Developer |
| 2026-12-17 | EDU-TC-002 | Removed CR-001 known-defect marker (commit 7dc2ae1, PR #51) | 1.1 | CR-001 | QA Lead |
| 2026-12-17 | EDU-SRS-001 | Added FR-09 portfolio PDF export (commit 0204510, PR #52) | 1.1 | CR-002 | Project Manager |
| 2026-12-17 | EDU-SRC-002 | Added PDF export with QR link (commits 99e73d6, 554d10b, PR #52) | 1.1 | CR-002 | Lead Developer |
| 2026-12-17 | EDU-TC-002 | Added portfolio export tests (commit c464c80, PR #52) | 1.1 | CR-002 | QA Lead |
| 2026-12-17 | EDU-CFG-001 | PDF export and QR code switches turned on (commit 31f8960, PR #53) | 1.1 | CR-002 | Configuration Manager |
| 2026-12-17 | EDU-SRC-002 | Faster portfolio listing with student index (commit ddac2e0, PR #54) | 1.2 | CR-003 | Lead Developer |
| 2026-12-17 | EDU-CFG-001 | Added query_cache switch (commit ddac2e0, PR #54); merge conflict resolved in PR #53 | 1.2 | CR-003 | Lead Developer |
| 2026-12-17 | EDU-DB-001 | Added index for listing a portfolio's items by date (PR #54, corrected in this update) | 1.1 | CR-003 | System Architect |
| 2026-12-17 | – | CR-004 (AI chatbot) rejected by CCB; no CI changed | – | CR-004 | Configuration Manager |
| 2026-12-18 | EDU-REL-001 | Added v1.1.0 release notes | 1.1 | CR-001, CR-002, CR-003 | Configuration Manager |
| 2026-12-18 | EDU-CFG-001 | Application version set to 1.1.0 | 1.2 | – | Configuration Manager |
| 2026-12-18 | EDU-SRS-001, SRC-001, SRC-002, CFG-001, DB-001, TC-002, REL-001 | Approved for release baseline v1.1.0 | – | CR-001, CR-002, CR-003 | Configuration Manager |
