# EduTrack Release Notes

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
