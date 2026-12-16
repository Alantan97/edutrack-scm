# Configuration Item (CI) Register – EduTrack

**Maintained by:** Configuration Manager
**Last updated:** 2026-12-05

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
| EDU-SRS-001 | Software Requirements Specification | `docs/requirements/SRS.pdf` | Requirement | Project Manager | 1.0 | v1.0.0-req | Approved (Baselined) |
| EDU-DES-001 | System Architecture Diagram | `docs/design/architecture.png` | Design | System Architect | 1.0 | v1.0.0-des | Approved (Baselined) |
| EDU-DES-002 | Entity Relationship Diagram (ERD) | `docs/design/erd.png` | Design | System Architect | 1.0 | v1.0.0-des | Approved (Baselined) |
| EDU-DES-003 | UML Use Case Diagram | `docs/design/use_case.png` | Design | System Architect | 1.0 | v1.0.0-des | Approved (Baselined) |
| EDU-DES-004 | Software Design Document (SDD) | `docs/design/SDD.pdf` | Design | System Architect | 1.0 | v1.0.0-des | Approved (Baselined) |
| EDU-SRC-001 | Login / Authentication Module | `src/login.py` | Source Code | Lead Developer | 1.0 | v1.0.0-prod | Approved (Baselined) |
| EDU-SRC-002 | Student Portfolio Module | `src/portfolio.py` | Source Code | Lead Developer | 1.0 | v1.0.0-prod | Approved (Baselined) |
| EDU-CFG-001 | Application Configuration | `config/app_config.json` | Configuration | Configuration Manager | 1.0 | v1.0.0-prod | Approved (Baselined) |
| EDU-DB-001 | Database Schema Script | `database/schema.sql` | Database | System Architect | 1.0 | v1.0.0-prod | Approved (Baselined) |
| EDU-TC-001 | Test Case Document | `docs/test/TestCases.pdf` | Test | QA Lead | 1.0 | v1.0.0-prod | Approved (Baselined) |
| EDU-TC-002 | Automated Login Tests | `tests/test_login.py` | Test | QA Lead | 1.0 | v1.0.0-prod | Approved (Baselined) |
| EDU-PIP-001 | CI/CD Workflow | `.github/workflows/ci.yml` | Configuration | QA Lead | 1.0 | v1.0.0-prod | Approved (Baselined) |
| EDU-REL-001 | Release Notes | `release/RELEASE_NOTES.md` | Release | Configuration Manager | 1.0 | v1.0.0-prod | Approved (Baselined) |

## Change History

| Date | CI ID | Change | Version | Related CR | Updated by |
|---|---|---|---|---|---|
| 2026-12-05 | All | Register created | – | – | Configuration Manager |
| 2026-12-15 | EDU-SRS-001 | Approved for Requirement Baseline | 1.0 | – | Configuration Manager |