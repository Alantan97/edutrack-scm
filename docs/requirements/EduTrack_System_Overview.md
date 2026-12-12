# EduTrack – System Overview

> **Purpose of this file:** a shared reference so every team member describes the **same system** in the SRS, design documents, database schema, test cases and code.
> If something here needs to change, discuss it with the team first and then update this file, so all documents stay consistent and traceable.

| Item | Detail |
|---|---|
| System name | EduTrack – Student Portfolio & Assessment Tracking System |
| Course | DEQ3093 Software Configuration Management |
| Document type | Supporting reference (input to EDU-SRS-001 and EDU-DES-001 to 004) |
| Version | 1.0 (initial scope for baseline `v1.0.0`) |

---

## 1. Background and Problem

Students at a university produce a lot of evidence of their learning: assignments, projects, certificates, competition results and co-curricular activities. Today this evidence is usually scattered across email, Google Drive, WhatsApp and paper files. As a result:

- Students struggle to show a complete record of their achievements when applying for internships, scholarships or jobs.
- Lecturers have no single place to set assessments, collect submissions, give marks and write feedback.
- The faculty cannot easily see a student's progress across a semester.

**EduTrack** is a web-based system that keeps a student's portfolio, assessments, grades and feedback in one place.

## 2. Objectives

1. Provide each student with a digital portfolio to store and organise their learning evidence.
2. Allow lecturers to create assessments, receive submissions, grade them and give feedback.
3. Allow students to monitor their grades and overall progress.
4. Allow administrators to manage user accounts and courses securely.
5. Protect student personal data according to the Personal Data Protection Act 2010 (PDPA).

## 3. Scope

### 3.1 In scope (version 1.0)

- Secure login with role-based access (Student, Lecturer, Admin)
- Student profile management
- Portfolio item upload, viewing, editing and deletion
- Assessment creation by lecturers
- Submission of work by students
- Grading and feedback by lecturers
- Progress report for students
- User and course management by administrators

### 3.2 Out of scope (version 1.0)

- Mobile application (web only)
- Integration with the university's official student information system
- Online payment of any kind
- Video conferencing or live classes
- AI-generated feedback or chatbot features

### 3.3 Planned future changes (handled through Change Requests)

| CR | Summary | Expected outcome |
|---|---|---|
| CR-001 | Login bug: account is not locked after repeated failed attempts | Bug fix in `login.py`; supports FR-01 and NFR-01 |
| CR-002 | Export portfolio as PDF with QR code for verification | New requirement **FR-09**, added in SRS v1.1 |
| CR-003 | Portfolio page loads slowly for students with many items | Query and index improvement; supports NFR-02 |
| CR-004 | Add an AI chatbot to answer student questions | **Rejected / deferred**: out of scope, high cost and privacy risk |

---

## 4. Users (Actors)

| Actor | Description | Main goals |
|---|---|---|
| **Student** | Undergraduate student enrolled in one or more courses | Build a portfolio, submit assessments, check grades and feedback |
| **Lecturer** | Academic staff who teaches one or more courses | Create assessments, grade submissions, give feedback, monitor students |
| **Admin** | Faculty IT or academic office staff | Create and manage user accounts, courses and enrolments |

Each user has **exactly one role**. Access to every page and function depends on that role.

---

## 5. System Modules

| Module | Description | Related requirements |
|---|---|---|
| M1 Authentication | Login, logout, password hashing, account lock, session timeout | FR-01, NFR-01 |
| M2 Profile | View and update personal and academic details | FR-02 |
| M3 Portfolio | Upload, view, edit, delete and categorise portfolio items | FR-03, FR-04 |
| M4 Assessment | Lecturer creates assessments; student submits work | FR-05 |
| M5 Grading & Feedback | Lecturer gives marks and written feedback | FR-06 |
| M6 Progress Report | Student sees grades and progress per course | FR-07 |
| M7 Administration | Manage users, courses and enrolments | FR-08 |

---

## 6. Functional Requirements

Use these **exact IDs** in the SRS, use case diagram, SDD, test cases and traceability matrix.

| ID | Requirement | Actor | Priority |
|---|---|---|---|
| **FR-01** | The system shall allow users to log in with a username and password and redirect them to the dashboard for their role. | All | High |
| **FR-02** | The system shall allow a student to view and update their profile (name, phone, programme, semester, profile photo). | Student | Medium |
| **FR-03** | The system shall allow a student to upload a portfolio item with a title, category, description, date and an attached file. | Student | High |
| **FR-04** | The system shall allow a student to view, search, filter by category, edit and delete their own portfolio items. Lecturers may view the portfolios of students in their courses. | Student, Lecturer | High |
| **FR-05** | The system shall allow a lecturer to create an assessment (title, description, course, due date, maximum mark), and allow enrolled students to submit a file before the due date. | Lecturer, Student | High |
| **FR-06** | The system shall allow a lecturer to enter a mark and written feedback for each submission. | Lecturer | High |
| **FR-07** | The system shall show a student their marks, feedback and overall progress (percentage completed and average mark) for each course. | Student | Medium |
| **FR-08** | The system shall allow an admin to create, update, deactivate and reset passwords for user accounts, and to manage courses and enrolments. | Admin | High |
| FR-09 | *(Added by CR-002 in v1.1)* The system shall allow a student to export their portfolio as a PDF that includes a QR code linking to a verification page. | Student | Medium |

## 7. Non-Functional Requirements

| ID | Category | Requirement |
|---|---|---|
| **NFR-01** | Security | Passwords shall be stored as salted hashes (e.g. bcrypt). An account shall be locked after **5** consecutive failed login attempts. A session shall expire after **30** minutes of inactivity. |
| **NFR-02** | Performance | Pages and searches shall respond within **3 seconds** for up to 200 concurrent users. |
| **NFR-03** | Usability | A new student shall be able to upload a portfolio item without training, in no more than 5 steps. |
| **NFR-04** | Availability | The system shall be available 99% of the time during the academic semester, excluding scheduled maintenance. |
| **NFR-05** | Privacy | Personal data shall be handled according to PDPA 2010. Students can see only their own data; lecturers only students in their courses. |
| **NFR-06** | Maintainability | All source code, documents and configuration shall be version-controlled in GitHub and follow the naming conventions in the README. |

> NFR-01's values match `config/app_config.json` (EDU-CFG-001): `max_login_attempts: 5`, `session_timeout_minutes: 30`.

---

## 8. Business Rules

| ID | Rule |
|---|---|
| BR-01 | Usernames are unique. Students use their matric number; staff use their staff ID. |
| BR-02 | Accepted portfolio and submission file types: PDF, DOCX, JPG, PNG. Maximum size 10 MB per file. |
| BR-03 | Portfolio categories: Assignment, Project, Certificate, Competition, Co-curricular, Other. |
| BR-04 | A student can submit only to assessments of courses they are enrolled in. |
| BR-05 | Submissions after the due date are accepted but marked **Late**. |
| BR-06 | A mark must be between 0 and the assessment's maximum mark. |
| BR-07 | Only an admin can unlock a locked account. |
| BR-08 | Deleting a user deactivates the account; records are kept for audit. |

---

## 9. Main Data Entities

The ERD (EDU-DES-002) and `database/schema.sql` (EDU-DB-001) should use these entities and attributes.

| Entity | Key attributes | Relationships |
|---|---|---|
| **User** | user_id (PK), username, password_hash, role, email, failed_attempts, is_locked, is_active, created_at | 1 User is 1 Student **or** 1 Lecturer |
| **Student** | student_id (PK), user_id (FK), matric_no, full_name, programme, semester, phone | 1 Student has many PortfolioItems, Enrolments, Submissions |
| **Lecturer** | lecturer_id (PK), user_id (FK), staff_no, full_name, department | 1 Lecturer teaches many Courses |
| **Course** | course_id (PK), course_code, course_name, semester, lecturer_id (FK) | 1 Course has many Assessments and Enrolments |
| **Enrolment** | enrolment_id (PK), student_id (FK), course_id (FK), enrolled_at | Links Student and Course (many-to-many) |
| **PortfolioItem** | item_id (PK), student_id (FK), title, category, description, file_path, item_date, uploaded_at | Many items belong to 1 Student |
| **Assessment** | assessment_id (PK), course_id (FK), title, description, due_date, max_mark | 1 Assessment has many Submissions |
| **Submission** | submission_id (PK), assessment_id (FK), student_id (FK), file_path, submitted_at, status (On time / Late) | 1 Submission has at most 1 Grade |
| **Grade** | grade_id (PK), submission_id (FK), lecturer_id (FK), mark, feedback, graded_at | 1-to-1 with Submission |

---

## 10. Main Workflows

**W1 Login (FR-01, NFR-01)**
1. User enters username and password.
2. System checks if the account is active and not locked.
3. If the password is correct, `failed_attempts` resets to 0 and the user goes to their role dashboard.
4. If wrong, `failed_attempts` increases by 1. At 5, the account is locked and the user sees "Account locked. Please contact the administrator."

**W2 Upload portfolio item (FR-03)**
1. Student opens *My Portfolio* and selects *Add Item*.
2. Student fills in title, category, description, date and attaches a file.
3. System checks file type and size (BR-02) and saves the item.
4. The item appears in the portfolio list.

**W3 Assessment cycle (FR-05, FR-06, FR-07)**
1. Lecturer creates an assessment for a course.
2. Enrolled students see it and submit a file.
3. Lecturer opens the submission, enters a mark and feedback.
4. Student sees the mark and feedback in their progress report.

**W4 Account administration (FR-08)**
1. Admin creates a user and assigns a role.
2. Admin can deactivate, unlock or reset the password of an account.

---

## 11. Technology Assumptions

| Layer | Choice |
|---|---|
| Presentation | Web browser (HTML/CSS) |
| Application | Python (modules in `src/`) |
| Data | SQLite for development (`edutrack.db`), as set in EDU-CFG-001 |
| Testing | `pytest` (automated tests in `tests/`) |
| Pipeline | GitHub Actions (`.github/workflows/ci.yml`) |
| Version control | Git and GitHub, following the branching model in the README |

> **Note:** As agreed with the lecturer, the **documents must be complete and realistic**, but the **system itself may be a simplified prototype**. `src/login.py` and `src/portfolio.py` only need to implement enough logic to demonstrate the SCM process (tests, CRs, merge conflict, releases).

---

## 12. How Each Document Uses This Overview

| CI ID | Document | Owner | Sections it should take from this file |
|---|---|---|---|
| EDU-SRS-001 | `docs/requirements/SRS.md` | Amirul | 1–8 (background, scope, users, FR, NFR, business rules) |
| EDU-DES-001 | `docs/design/architecture.png` | Izzati | 5, 11 (modules and layers) |
| EDU-DES-002 | `docs/design/erd.png` | Izzati | 9 (entities and relationships) |
| EDU-DES-003 | `docs/design/use_case.png` | Izzati | 4, 6 (actors and FR-01 to FR-08) |
| EDU-DES-004 | `docs/design/SDD.md` | Izzati | 5, 9, 10, 11 |
| EDU-DB-001 | `database/schema.sql` | Izzati | 9 |
| EDU-SRC-001/002 | `src/login.py`, `src/portfolio.py` | Feez | 10 (W1, W2), BR-01 to BR-03 |
| EDU-TC-001 | `docs/test/TestCases.md` | Atiqah | 6, 7, 8 (one or more test cases per FR, plus NFR-01) |
| EDU-TC-002 | `tests/test_login.py` | Atiqah | 10 (W1) |
| EDU-REL-001 | `release/RELEASE_NOTES.md` | Alan | 3.3, 6 |

## 13. Glossary

| Term | Meaning |
|---|---|
| Portfolio item | A piece of evidence of learning, e.g. an assignment, certificate or project |
| Assessment | A task set by a lecturer that students submit for marks |
| Submission | A file a student sends for an assessment |
| Matric number | A student's unique university ID |
| PDPA | Personal Data Protection Act 2010 (Malaysia) |
| CI | Configuration Item – any file controlled under SCM, identified as `EDU-<TYPE>-<NNN>` |
| CR | Change Request – a formal request to change a baselined CI |
