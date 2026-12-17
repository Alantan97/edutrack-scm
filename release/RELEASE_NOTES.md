# EduTrack Release Notes

**CI ID:** EDU-REL-001 | **Current release:** v1.1.0 | **Maintained by:** Configuration Manager

Newest release first. Each release is a tagged baseline on `main`.

---

# Release v1.1.0

| Item | Detail |
|---|---|
| Release | v1.1.0 (tag `v1.1.0`) |
| Release date | 18 December 2026 |
| Prepared by | Configuration Manager |
| Approved by | Change Control Board (CCB) |
| Previous release | v1.0.0 (`v1.0.0-prod`) |
| Change Requests included | CR-001, CR-002, CR-003 |
| Change Requests not included | CR-004 (rejected by CCB) |

## 1. Summary

This release adds the three approved Change Requests since v1.0.0: one defect fix, one new feature and one performance improvement. Every change went through a CR, impact analysis, approval, a reviewed Pull Request and the automated pipeline before it was merged.

## 2. Changes

| CR | Type | Change | Pull Request |
|---|---|---|---|
| CR-001 | Defect fix | The account is now locked after 5 failed login attempts (NFR-01). | #51 |
| CR-002 | New feature | Students can export their portfolio as a PDF with a QR verification link (new FR-09). | #52, #53 |
| CR-003 | Performance | A student's portfolio list now loads from a per-student index instead of scanning all items (NFR-02). A matching database index was added. | #54 |

CR-004 (AI chatbot) was rejected by the CCB because of high cost, privacy risk (NFR-05) and being out of scope. Its record is kept in GitHub Issue #55.

## 3. Configuration Items Changed

| CI ID | Item | File | v1.0.0 | v1.1.0 | CR |
|---|---|---|---|---|---|
| EDU-SRS-001 | Software Requirements Specification | `docs/requirements/SRS.pdf` | 1.0 | 1.1 | CR-002 |
| EDU-SRC-001 | Login / Authentication Module | `src/login.py` | 1.0 | 1.1 | CR-001 |
| EDU-SRC-002 | Student Portfolio Module | `src/portfolio.py` | 1.0 | 1.2 | CR-002, CR-003 |
| EDU-CFG-001 | Application Configuration | `config/app_config.json` | 1.0 | 1.2 | CR-002, CR-003 |
| EDU-DB-001 | Database Schema Script | `database/schema.sql` | 1.0 | 1.1 | CR-003 |
| EDU-TC-002 | Automated Tests | `tests/test_login.py`, `tests/test_portfolio_export.py` | 1.0 | 1.1 | CR-001, CR-002 |
| EDU-REL-001 | Release Notes | `release/RELEASE_NOTES.md` | 1.0 | 1.1 | – |

All other CIs (EDU-DES-001 to 004, EDU-TC-001, EDU-PIP-001) are unchanged from v1.0.0.

## 4. Configuration

| Setting | v1.0.0 | v1.1.0 |
|---|---|---|
| Application version | 1.0.0 | 1.1.0 |
| PDF export (`pdf_export`) | Disabled | Enabled |
| QR code (`qr_code`) | Disabled | Enabled |
| Query cache (`query_cache`) | – | Enabled |
| Session timeout | 30 minutes | 30 minutes |
| Max login attempts | 5 | 5 |

## 5. Test Results

- Automated tests run on GitHub Actions (Python 3.10, 3.11 and 3.12) for every Pull Request and push to `develop` and `main`.
- Result: **60 passed, 0 failed** (32 login tests, 28 portfolio export tests).
- The CR-001 expected failure from v1.0.0 has been removed because the defect is fixed.

## 6. Known Issues

None.

## 7. How to Roll Back

If a serious problem is found, `main` can be returned to the previous baseline by checking out tag `v1.0.0-prod`. No data migration is needed: the new database index can be dropped safely.

---

# Release v1.0.0

| Item | Detail |
|---|---|
| CI ID | EDU-REL-001 |
| Release | v1.0.0 (Product Baseline `v1.0.0-prod`) |
| Release date | 17 December 2026 |
| Prepared by | Configuration Manager |
| Approved by | Change Control Board (CCB) |
| Previous baselines | `v1.0.0-req` (Requirements), `v1.0.0-des` (Design) |

## 1. Summary

This is the first official release of EduTrack, the Student Portfolio and Assessment Management System. It freezes all approved requirements, design, source code, tests and configuration as the Product Baseline. From this point, any change must go through a formal Change Request (CR).

## 2. Configuration Items in this Release

| CI ID | Item | File | Version |
|---|---|---|---|
| EDU-SRS-001 | Software Requirements Specification | `docs/requirements/SRS.pdf` | 1.0 |
| EDU-DES-001 | System Architecture Diagram | `docs/design/architecture.png` | 1.0 |
| EDU-DES-002 | Entity Relationship Diagram | `docs/design/erd.png` | 1.0 |
| EDU-DES-003 | UML Use Case Diagram | `docs/design/use_case.png` | 1.0 |
| EDU-DES-004 | Software Design Document | `docs/design/SDD.pdf` | 1.0 |
| EDU-SRC-001 | Login / Authentication Module | `src/login.py` | 1.0 |
| EDU-SRC-002 | Student Portfolio Module | `src/portfolio.py` | 1.0 |
| EDU-CFG-001 | Application Configuration | `config/app_config.json` | 1.0 |
| EDU-DB-001 | Database Schema Script | `database/schema.sql` | 1.0 |
| EDU-TC-001 | Test Case Document | `docs/test/TestCases.pdf` | 1.0 |
| EDU-TC-002 | Automated Login Tests | `tests/test_login.py` | 1.0 |
| EDU-PIP-001 | CI/CD Workflow | `.github/workflows/ci.yml` | 1.0 |
| EDU-REL-001 | Release Notes | `release/RELEASE_NOTES.md` | 1.0 |

## 3. Features

The prototype implements:

- **Login and logout** with role-based dashboards for Student, Lecturer and Admin (FR-01)
- **Secure passwords** stored as salted hashes (NFR-01)
- **Session timeout** after 30 minutes of inactivity (NFR-01)
- **Admin account control:** register users, deactivate accounts and unlock locked accounts (FR-08)
- **Student portfolio:** add, view, edit and delete portfolio items, with file type and size checks (FR-03, FR-04)

The other requirements (FR-02, FR-05 to FR-07) are fully specified in the SRS and SDD. They are not implemented in this prototype.

## 4. Configuration

| Setting | Value |
|---|---|
| Environment | development |
| Database | SQLite (`edutrack.db`) |
| Session timeout | 30 minutes |
| Max login attempts | 5 |
| PDF export / QR code | Disabled (planned in CR-002) |

## 5. Test Results

- Automated tests run on GitHub Actions for every Pull Request and push to `develop` and `main`.
- Result: **31 passed, 1 expected failure (xfail), 0 failed.**
- The expected failure is the known defect listed below.
- Manual test results are recorded in the Test Case Document (EDU-TC-001).

## 6. Known Issues

| ID | Issue | Planned Fix |
|---|---|---|
| CR-001 | The account is not locked after 5 failed login attempts, as required by NFR-01. | Hotfix in v1.1.0 |

## 7. Planned for v1.1.0

- **CR-001:** fix the account lock defect
- **CR-002:** export a portfolio as PDF with a QR code (new FR-09)
- **CR-003:** improve portfolio loading speed
