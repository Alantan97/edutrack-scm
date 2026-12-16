"""
EduTrack - Automated Login Tests
CI ID     : EDU-TC-002
Version   : 1.0
Owner     : QA Lead
Tests     : EDU-SRC-001 (src/login.py) and EDU-CFG-001 (config/app_config.json)
Covers    : FR-01, NFR-01, BR-01, BR-07, workflow W1 (System Overview section 10)
Based on  : EDU-TC-001 test cases AUTH-01A, AUTH-01B, AUTH-02A, AUTH-03A,
            AUTH-03B, AUTH-04A, SEC-01A, ADM-01B, ADM-02A, ADM-02B

Run locally from the repository root:
    python -m pytest tests/ -v

The test accounts below are the same seed accounts listed in EDU-TC-001.
"""

import json
import sys
import time
from pathlib import Path

import pytest

# Make src/ importable without packaging (src/ has no __init__.py).
REPO_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO_ROOT / "src"))

from login import (  # noqa: E402
    DASHBOARDS,
    MSG_INACTIVE,
    MSG_INVALID,
    MSG_LOCKED,
    AuthService,
    hash_password,
    load_config,
    verify_password,
)

CONFIG_FILE = REPO_ROOT / "config" / "app_config.json"

# Seed accounts from EDU-TC-001 ("Test accounts" table)
STUDENT_A = "A22CS0001"
STUDENT_B = "A22CS0002"
STUDENT_C = "A22CS0003"
STUDENT_D = "A22CS0008"   # locked account
LECTURER_X = "L1001"
ADMIN = "ADM001"
PASSWORD = "Test@1234"
ADMIN_PASSWORD = "Admin@1234"
WRONG_PASSWORD = "Wrong@123"


# --------------------------------------------------------------------------
# Fixtures
# --------------------------------------------------------------------------

@pytest.fixture
def config():
    """Login settings read from EDU-CFG-001 (DC-05: not hard-coded)."""
    return load_config(CONFIG_FILE)


@pytest.fixture
def auth(config):
    """A fresh AuthService loaded with the EDU-TC-001 seed accounts."""
    service = AuthService(config)
    service.register_user(STUDENT_A, PASSWORD, "Student")
    service.register_user(STUDENT_B, PASSWORD, "Student")
    service.register_user(STUDENT_C, PASSWORD, "Student")
    service.register_user(STUDENT_D, PASSWORD, "Student")
    service.register_user(LECTURER_X, PASSWORD, "Lecturer")
    service.register_user(ADMIN, ADMIN_PASSWORD, "Admin")

    # Student D starts locked (is_locked = 1, failed_attempts = 5)
    student_d = service.users[STUDENT_D]
    student_d.is_locked = True
    student_d.failed_attempts = config["max_login_attempts"]
    return service


def fail_login(auth, username, times):
    """Enter a wrong password `times` times and return the last result."""
    result = None
    for _ in range(times):
        result = auth.login(username, WRONG_PASSWORD)
    return result


# --------------------------------------------------------------------------
# AUTH-01A  Successful login for each role (FR-01)
# --------------------------------------------------------------------------

@pytest.mark.parametrize(
    "username, password, role",
    [
        (STUDENT_A, PASSWORD, "Student"),
        (LECTURER_X, PASSWORD, "Lecturer"),
        (ADMIN, ADMIN_PASSWORD, "Admin"),
    ],
)
def test_auth_01a_valid_login_redirects_to_role_dashboard(auth, username, password, role):
    result = auth.login(username, password)

    assert result.success is True
    assert result.redirect == DASHBOARDS[role]
    assert result.session_id in auth.sessions


# --------------------------------------------------------------------------
# AUTH-01B  Invalid or missing credentials (FR-01)
# --------------------------------------------------------------------------

def test_auth_01b_wrong_password_is_refused(auth):
    result = auth.login(STUDENT_A, WRONG_PASSWORD)

    assert result.success is False
    assert result.message == MSG_INVALID
    assert result.session_id == ""


def test_auth_01b_unknown_user_gets_same_message(auth):
    """The message must not reveal whether the username or the password was wrong."""
    wrong_password = auth.login(STUDENT_A, WRONG_PASSWORD)
    unknown_user = auth.login("NOBODY99", PASSWORD)

    assert unknown_user.success is False
    assert unknown_user.message == wrong_password.message


def test_auth_01b_empty_fields_are_refused_and_not_counted(auth):
    result = auth.login("", "")

    assert result.success is False
    assert all(user.failed_attempts == 0
               for name, user in auth.users.items() if name != STUDENT_D)


def test_auth_01b_no_session_without_login(auth):
    """Opening a dashboard directly without a session returns no user."""
    assert auth.get_session_user("not-a-real-session") is None


# --------------------------------------------------------------------------
# AUTH-02A  Logout (FR-01)
# --------------------------------------------------------------------------

def test_auth_02a_logout_ends_session(auth):
    session_id = auth.login(STUDENT_A, PASSWORD).session_id
    assert auth.get_session_user(session_id).username == STUDENT_A

    auth.logout(session_id)

    assert session_id not in auth.sessions
    assert auth.get_session_user(session_id) is None


def test_auth_02a_logout_twice_does_not_crash(auth):
    session_id = auth.login(STUDENT_A, PASSWORD).session_id
    auth.logout(session_id)
    auth.logout(session_id)  # pressing Logout again must be harmless
    assert auth.get_session_user(session_id) is None


# --------------------------------------------------------------------------
# AUTH-03A  Account lock after 5 failed attempts (FR-01, NFR-01, BR-07)
# Known defect in v1.0.0: tracked as CR-001.
# strict=True: once CR-001 is fixed this test passes, pytest reports XPASS
# as a failure, and the marker must be removed in the CR-001 Pull Request.
# --------------------------------------------------------------------------

def test_auth_03a_four_failures_do_not_lock(auth, config):
    fail_login(auth, STUDENT_A, config["max_login_attempts"] - 1)

    user = auth.users[STUDENT_A]
    assert user.failed_attempts == config["max_login_attempts"] - 1
    assert user.is_locked is False
    assert auth.login(STUDENT_A, PASSWORD).success is True


@pytest.mark.xfail(
    strict=True,
    reason="CR-001: account is not locked after repeated failed attempts (v1.0.0 defect)",
)
def test_auth_03a_fifth_failure_locks_account(auth, config):
    max_attempts = config["max_login_attempts"]

    result = fail_login(auth, STUDENT_A, max_attempts)
    user = auth.users[STUDENT_A]

    assert result.message == MSG_LOCKED
    assert user.failed_attempts == max_attempts
    assert user.is_locked is True

    # Correct password is still refused while locked
    retry = auth.login(STUDENT_A, PASSWORD)
    assert retry.success is False
    assert retry.message == MSG_LOCKED


# --------------------------------------------------------------------------
# AUTH-03B  Successful login resets the failed-attempt counter (FR-01, NFR-01)
# --------------------------------------------------------------------------

def test_auth_03b_successful_login_resets_counter(auth, config):
    fail_login(auth, STUDENT_A, 3)
    assert auth.users[STUDENT_A].failed_attempts == 3

    result = auth.login(STUDENT_A, PASSWORD)
    assert result.success is True
    assert auth.users[STUDENT_A].failed_attempts == 0

    auth.logout(result.session_id)
    fail_login(auth, STUDENT_A, config["max_login_attempts"] - 1)
    assert auth.users[STUDENT_A].is_locked is False
    assert auth.login(STUDENT_A, PASSWORD).success is True


# --------------------------------------------------------------------------
# AUTH-04A  Session timeout after 30 minutes of inactivity (NFR-01)
# --------------------------------------------------------------------------

def test_auth_04a_session_active_after_29_minutes(auth):
    session_id = auth.login(STUDENT_A, PASSWORD).session_id
    start = auth.sessions[session_id]["last_active"]

    user = auth.get_session_user(session_id, now=start + 29 * 60)

    assert user is not None
    assert user.username == STUDENT_A


def test_auth_04a_session_expires_after_timeout(auth, config):
    session_id = auth.login(STUDENT_A, PASSWORD).session_id
    start = auth.sessions[session_id]["last_active"]
    timeout = config["session_timeout_minutes"] * 60

    user = auth.get_session_user(session_id, now=start + timeout + 1)

    assert user is None
    assert session_id not in auth.sessions


def test_auth_04a_activity_extends_session(auth):
    """Each request resets the idle timer, so an active user is not logged out."""
    session_id = auth.login(STUDENT_A, PASSWORD).session_id
    start = auth.sessions[session_id]["last_active"]

    assert auth.get_session_user(session_id, now=start + 20 * 60) is not None
    assert auth.get_session_user(session_id, now=start + 40 * 60) is not None


def test_auth_04a_can_log_in_again_after_timeout(auth, config):
    session_id = auth.login(STUDENT_A, PASSWORD).session_id
    later = time.time() + config["session_timeout_minutes"] * 60 + 1
    assert auth.get_session_user(session_id, now=later) is None

    assert auth.login(STUDENT_A, PASSWORD).redirect == DASHBOARDS["Student"]


# --------------------------------------------------------------------------
# SEC-01A  Password storage and configuration (NFR-01, DC-05)
# --------------------------------------------------------------------------

def test_sec_01a_password_not_stored_as_plain_text(auth):
    stored = auth.users[STUDENT_A].password_hash

    assert PASSWORD not in stored
    assert verify_password(PASSWORD, stored) is True
    assert verify_password(WRONG_PASSWORD, stored) is False


def test_sec_01a_same_password_gives_different_hashes(auth):
    """Student A and Student C share a password; salting makes the hashes differ."""
    assert auth.users[STUDENT_A].password_hash != auth.users[STUDENT_C].password_hash


def test_sec_01a_hash_password_is_repeatable_with_same_salt():
    first = hash_password(PASSWORD)
    salt = first.split("$", 1)[0]

    assert hash_password(PASSWORD, salt) == first


def test_sec_01a_config_values_match_nfr_01():
    with open(CONFIG_FILE, encoding="utf-8") as f:
        raw = json.load(f)

    assert raw["ci_id"] == "EDU-CFG-001"
    assert raw["max_login_attempts"] == 5
    assert raw["session_timeout_minutes"] == 30


def test_sec_01a_login_module_reads_config(config):
    assert config == {"max_login_attempts": 5, "session_timeout_minutes": 30}


# --------------------------------------------------------------------------
# ADM-01B  Unique usernames and valid roles (BR-01, FR-08 user part)
# --------------------------------------------------------------------------

def test_adm_01b_duplicate_username_rejected(auth):
    with pytest.raises(ValueError):
        auth.register_user(STUDENT_A, "Other@1234", "Student")

    assert list(auth.users).count(STUDENT_A) == 1


@pytest.mark.parametrize("bad_role", ["", "Guest", "student", None])
def test_adm_01b_invalid_role_rejected(auth, bad_role):
    with pytest.raises(ValueError):
        auth.register_user("A22CS0011", PASSWORD, bad_role)

    assert "A22CS0011" not in auth.users


# --------------------------------------------------------------------------
# ADM-02A  Deactivated account cannot log in (BR-08, UC-01 exception 3a)
# --------------------------------------------------------------------------

def test_adm_02a_deactivated_account_refused(auth):
    auth.users[STUDENT_C].is_active = False

    result = auth.login(STUDENT_C, PASSWORD)

    assert result.success is False
    assert result.message == MSG_INACTIVE
    assert STUDENT_C in auth.users  # record is kept for audit


# --------------------------------------------------------------------------
# ADM-02B  Locked account and admin unlock (BR-07)
# --------------------------------------------------------------------------

def test_adm_02b_locked_account_refused(auth):
    result = auth.login(STUDENT_D, PASSWORD)

    assert result.success is False
    assert result.message == MSG_LOCKED


def test_adm_02b_admin_can_unlock(auth):
    auth.unlock_account(ADMIN, STUDENT_D)

    user = auth.users[STUDENT_D]
    assert user.is_locked is False
    assert user.failed_attempts == 0
    assert auth.login(STUDENT_D, PASSWORD).redirect == DASHBOARDS["Student"]


@pytest.mark.parametrize("not_admin", [STUDENT_A, LECTURER_X, "NOBODY99"])
def test_adm_02b_only_admin_can_unlock(auth, not_admin):
    with pytest.raises(PermissionError):
        auth.unlock_account(not_admin, STUDENT_D)

    assert auth.users[STUDENT_D].is_locked is True
