-- =====================================================================
-- EduTrack: Student Portfolio & Assessment Management System
-- Database Schema Script
-- CI ID    : EDU-DB-001
-- Version  : 1.1 (CR-003)
-- Baseline : v1.0.0-prod
-- Owner    : System / Security Architect
-- DBMS     : MySQL 8.0
-- Design   : Implements the ERD in docs/design/erd.png (EDU-DES-002)
-- =====================================================================

CREATE DATABASE IF NOT EXISTS edutrack
  CHARACTER SET utf8mb4
  COLLATE utf8mb4_unicode_ci;

USE edutrack;

-- ---------------------------------------------------------------------
-- 1. USERS: every account (student, lecturer, admin)
--    Security: only a password HASH is stored, never the plain password.
-- ---------------------------------------------------------------------
CREATE TABLE users (
  user_id        INT AUTO_INCREMENT PRIMARY KEY,
  full_name      VARCHAR(100)  NOT NULL,
  email          VARCHAR(150)  NOT NULL UNIQUE,
  password_hash  VARCHAR(255)  NOT NULL,
  role           ENUM('student', 'lecturer', 'admin') NOT NULL DEFAULT 'student',
  is_active      BOOLEAN       NOT NULL DEFAULT TRUE,
  created_at     DATETIME      NOT NULL DEFAULT CURRENT_TIMESTAMP
);

-- ---------------------------------------------------------------------
-- 2. PORTFOLIOS: one or more portfolios owned by a student
-- ---------------------------------------------------------------------
CREATE TABLE portfolios (
  portfolio_id   INT AUTO_INCREMENT PRIMARY KEY,
  student_id     INT           NOT NULL,
  title          VARCHAR(150)  NOT NULL,
  description    TEXT,
  created_at     DATETIME      NOT NULL DEFAULT CURRENT_TIMESTAMP,
  updated_at     DATETIME      NOT NULL DEFAULT CURRENT_TIMESTAMP
                               ON UPDATE CURRENT_TIMESTAMP,
  CONSTRAINT fk_portfolio_student
    FOREIGN KEY (student_id) REFERENCES users(user_id)
    ON DELETE CASCADE
);

-- ---------------------------------------------------------------------
-- 3. PORTFOLIO_ITEMS: files/evidence uploaded into a portfolio
--    Security: only the stored file path is kept here; files live in
--    the protected upload folder, not in the database.
-- ---------------------------------------------------------------------
CREATE TABLE portfolio_items (
  item_id        INT AUTO_INCREMENT PRIMARY KEY,
  portfolio_id   INT           NOT NULL,
  title          VARCHAR(150)  NOT NULL,
  file_path      VARCHAR(255)  NOT NULL,
  uploaded_at    DATETIME      NOT NULL DEFAULT CURRENT_TIMESTAMP,
  CONSTRAINT fk_item_portfolio
    FOREIGN KEY (portfolio_id) REFERENCES portfolios(portfolio_id)
    ON DELETE CASCADE
);

-- ---------------------------------------------------------------------
-- 4. ASSESSMENTS: a lecturer's mark and feedback on a portfolio item
-- ---------------------------------------------------------------------
CREATE TABLE assessments (
  assessment_id  INT AUTO_INCREMENT PRIMARY KEY,
  item_id        INT           NOT NULL,
  lecturer_id    INT           NOT NULL,
  mark           DECIMAL(5,2)  NOT NULL CHECK (mark BETWEEN 0 AND 100),
  feedback       TEXT,
  assessed_at    DATETIME      NOT NULL DEFAULT CURRENT_TIMESTAMP,
  CONSTRAINT fk_assessment_item
    FOREIGN KEY (item_id) REFERENCES portfolio_items(item_id)
    ON DELETE CASCADE,
  CONSTRAINT fk_assessment_lecturer
    FOREIGN KEY (lecturer_id) REFERENCES users(user_id)
    ON DELETE RESTRICT
);

-- ---------------------------------------------------------------------
-- 5. LOGIN_AUDIT: security log of login activity (traceability)
--    Records are kept even if the user account is later deleted.
-- ---------------------------------------------------------------------
CREATE TABLE login_audit (
  log_id         INT AUTO_INCREMENT PRIMARY KEY,
  user_id        INT           NULL,
  event          ENUM('LOGIN_SUCCESS', 'LOGIN_FAILED', 'LOGOUT') NOT NULL,
  ip_address     VARCHAR(45),
  created_at     DATETIME      NOT NULL DEFAULT CURRENT_TIMESTAMP,
  CONSTRAINT fk_audit_user
    FOREIGN KEY (user_id) REFERENCES users(user_id)
    ON DELETE SET NULL
);

-- ---------------------------------------------------------------------
-- Indexes for common lookups
-- ---------------------------------------------------------------------
CREATE INDEX idx_portfolio_student  ON portfolios(student_id);
CREATE INDEX idx_item_portfolio     ON portfolio_items(portfolio_id);
CREATE INDEX idx_assessment_item    ON assessments(item_id);
CREATE INDEX idx_audit_user_time    ON login_audit(user_id, created_at);
-- CR-003 (NFR-02): list a portfolio's items by date without a full scan
CREATE INDEX idx_item_portfolio_date ON portfolio_items(portfolio_id, uploaded_at);
