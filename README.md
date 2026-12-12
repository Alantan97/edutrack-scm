# EduTrack: Student Portfolio & Assessment Management System

SCM project repository for **DEQ3093 Software Configuration Management – Group Assignment 1**.

This repository is managed with formal Software Configuration Management (SCM) practices:
configuration identification, change control, status accounting and audit.

---

## Team & SCM Roles

| No. | Name | SCM Role | Key Responsibilities | GitHub |
|---|---|---|---|---|
| 1 | Amirul | Project Manager (PM) | Schedule, resources, PM approvals, CSA coordination, project board | https://github.com/Mijique |
| 2 | Alan | Configuration Manager | CI Register, baselines, branch protection, CSA report | [@Alantan97](https://github.com/Alantan97) |
| 3 | Feez | Lead Developer | Check-out/check-in, branching, Pull Requests, merge conflict resolution | |
| 4 | Atiqah | QA Lead | Controlled library testing, regression tests, CI/CD checks | |
| 5 | Izzati | System / Security Architect | Technical & security impact analysis, CCB member | |

## Folder Ownership

| Folder / File | Owner | Contents | CI ID |
|---|---|---|---|
| `docs/requirements/` | Amirul (PM) | `SRS.md` | EDU-SRS-001 |
| `docs/design/` | Izzati (Architect) | `architecture.png`, `erd.png`, `use_case.png`, `SDD.md` | EDU-DES-001 – 004 |
| `database/` | Izzati (Architect) | `schema.sql` | EDU-DB-001 |
| `src/` | Feez (Lead Developer) | `login.py`, `portfolio.py` | EDU-SRC-001, 002 |
| `docs/test/` | Atiqah (QA Lead) | `TestCases.md` | EDU-TC-001 |
| `tests/` | Atiqah (QA Lead) | `test_login.py` | EDU-TC-002 |
| `.github/workflows/` | Atiqah (QA Lead) | `ci.yml` | EDU-PIP-001 |
| `docs/scm/` | Alan (Configuration Manager) | `CI_Register.md`, CSA log, v1.1.0 CSA report | – |
| `config/` | Alan (Configuration Manager) | `app_config.json` | EDU-CFG-001 |
| `release/` | Alan (Configuration Manager) | `RELEASE_NOTES.md` | EDU-REL-001 |
| `README.md`, `.github/` templates | Alan (Configuration Manager) | Repository rules, CR and PR templates | – |

---

## System Library Architecture (Branching Strategy)

| Tier | Branch | Purpose | Who can change it |
|---|---|---|---|
| **Static** | `main` | Protected. Approved baselines and releases only. | Pull Request + 1 approval |
| **Controlled** | `develop` | Integration and QA testing. | Pull Request + review |
| **Dynamic** | `feature/*`, `hotfix/*` | Developer work and experiments. | The developer |

**Flow:** `feature/*` or `hotfix/*` → Pull Request → `develop` (QA tests) → Pull Request → `main` (baseline / release)

**Rule:** nobody pushes directly to `main`.

---

## Baselines

| Tag | Baseline | Contents |
|---|---|---|
| `v1.0.0-req` | Requirement Baseline | Approved SRS |
| `v1.0.0-des` | Design Baseline | Architecture diagram, ERD, Use Case diagram, SDD |
| `v1.0.0-prod` | Product Baseline | Source code, test results, database scripts, release notes |
| `v1.1.0` | Release after change requests | CR-001 to CR-003 implemented |

---

## Naming Conventions

- **Configuration Item IDs:** `EDU-<TYPE>-<NNN>` (e.g. `EDU-SRS-001`). See [docs/scm/CI_Register.md](docs/scm/CI_Register.md).
- **Branches:** `feature/<short-name>`, `hotfix/CR-<NNN>-<short-name>`, `feature/CR-<NNN>-<short-name>`
- **Change Requests:** `CR-001`, `CR-002`, … (created as GitHub Issues with the *Change Request* template)
- **Commit messages:** start with a verb and name the item or CR, e.g. `Add SRS document (EDU-SRS-001)` or `Fix login password check (CR-001)`
- **Versions:** `MAJOR.MINOR.PATCH` (e.g. `1.1.0`)

---

## How to work on this repository (check-out / check-in)

```bash
# 1. Get the latest controlled version
git checkout develop
git pull

# 2. Check out: create your own branch
git checkout -b feature/your-task

# 3. Make your changes, then check in
git add .
git commit -m "Add <what> (<CI ID or CR ID>)"
git push origin feature/your-task
```

Then open a **Pull Request into `develop`** on GitHub and ask a teammate to review it.

---

## Folder Structure

```
docs/requirements/   SRS (Requirement Baseline)
docs/design/         Architecture, ERD, Use Case, SDD (Design Baseline)
docs/test/           Test cases and test results
docs/scm/            CI Register, CSA log and SCM records
src/                 Source code
config/              Configuration files
database/            Database scripts
tests/               Automated tests
release/             Release notes
.github/             Issue / PR templates and CI/CD workflows
```
