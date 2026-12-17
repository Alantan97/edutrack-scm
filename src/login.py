"""
EduTrack - Login / Authentication Module
CI ID   : EDU-SRC-001
Version : 1.1
Covers  : FR-01, NFR-01 (CR-001 account lock fix), workflow W1, BR-01, BR-07

Simplified prototype: users are kept in memory (no database yet).
Passwords are stored as salted hashes (PBKDF2-SHA256, Python standard library).
"""

import hashlib
import hmac
import json
import os
import time
from dataclasses import dataclass, field
from pathlib import Path

CONFIG_PATH = Path(__file__).resolve().parent.parent / "config" / "app_config.json"

ROLES = ("Student", "Lecturer", "Admin")

DASHBOARDS = {
    "Student": "/student/dashboard",
    "Lecturer": "/lecturer/dashboard",
    "Admin": "/admin/dashboard",
}

MSG_LOCKED = "Account locked. Please contact the administrator."
MSG_INACTIVE = "Account is deactivated. Please contact the administrator."
MSG_INVALID = "Invalid username or password."


def load_config(path=CONFIG_PATH):
    """Read login settings from EDU-CFG-001."""
    with open(path, encoding="utf-8") as f:
        config = json.load(f)
    return {
        "max_login_attempts": config.get("max_login_attempts", 5),
        "session_timeout_minutes": config.get("session_timeout_minutes", 30),
    }


def hash_password(password, salt=None):
    """Return 'salt$hash' for a password (salted hash, NFR-01)."""
    if salt is None:
        salt = os.urandom(16).hex()
    digest = hashlib.pbkdf2_hmac("sha256", password.encode(), bytes.fromhex(salt), 100_000)
    return f"{salt}${digest.hex()}"


def verify_password(password, password_hash):
    salt, _ = password_hash.split("$", 1)
    return hmac.compare_digest(hash_password(password, salt), password_hash)


@dataclass
class User:
    user_id: int
    username: str
    password_hash: str
    role: str
    email: str = ""
    failed_attempts: int = 0
    is_locked: bool = False
    is_active: bool = True
    created_at: float = field(default_factory=time.time)


@dataclass
class LoginResult:
    success: bool
    message: str
    redirect: str = ""
    session_id: str = ""


class AuthService:
    def __init__(self, config=None):
        self.config = config or load_config()
        self.users = {}       # username -> User
        self.sessions = {}    # session_id -> {"username", "last_active"}
        self._next_id = 1

    # ----- user management (used by Admin, FR-08) -----

    def register_user(self, username, password, role, email=""):
        if role not in ROLES:
            raise ValueError(f"Role must be one of {ROLES}")
        if username in self.users:  # BR-01: usernames are unique
            raise ValueError("Username already exists")
        user = User(self._next_id, username, hash_password(password), role, email)
        self.users[username] = user
        self._next_id += 1
        return user

    def unlock_account(self, admin_username, username):
        """BR-07: only an admin can unlock a locked account."""
        admin = self.users.get(admin_username)
        if admin is None or admin.role != "Admin":
            raise PermissionError("Only an admin can unlock accounts")
        user = self.users[username]
        user.is_locked = False
        user.failed_attempts = 0

    # ----- login / logout (FR-01, W1) -----

    def login(self, username, password):
        user = self.users.get(username)
        if user is None:
            return LoginResult(False, MSG_INVALID)

        # W1 step 2: account must be active and not locked
        if not user.is_active:
            return LoginResult(False, MSG_INACTIVE)
        if user.is_locked:
            return LoginResult(False, MSG_LOCKED)

        # W1 step 3: correct password
        if verify_password(password, user.password_hash):
            user.failed_attempts = 0
            session_id = os.urandom(16).hex()
            self.sessions[session_id] = {"username": username, "last_active": time.time()}
            return LoginResult(True, "Login successful", DASHBOARDS[user.role], session_id)

        # W1 step 4: wrong password
        user.failed_attempts += 1
        if user.failed_attempts >= self.config["max_login_attempts"]:
            user.is_locked = True
            return LoginResult(False, MSG_LOCKED)
        return LoginResult(False, MSG_INVALID)

    def logout(self, session_id):
        self.sessions.pop(session_id, None)

    # ----- session timeout (NFR-01) -----

    def get_session_user(self, session_id, now=None):
        """Return the logged-in User, or None if the session expired or does not exist."""
        now = time.time() if now is None else now
        session = self.sessions.get(session_id)
        if session is None:
            return None
        timeout = self.config["session_timeout_minutes"] * 60
        if now - session["last_active"] > timeout:
            self.logout(session_id)
            return None
        session["last_active"] = now
        return self.users[session["username"]]
