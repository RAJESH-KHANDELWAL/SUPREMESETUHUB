"""User persistence and password verification services."""

from __future__ import annotations

import hashlib
import hmac
import re
import secrets
from typing import Optional

from backend.database.service import DatabaseService
from backend.identity.generator import IdentityGenerator
from backend.authentication.user_management.model import User


class UserService:
    """Manage user accounts and securely store password hashes."""

    PASSWORD_ITERATIONS = 310000
    PASSWORD_SALT_BYTES = 32

    def __init__(self, identifier_verifier=None, database_service=None):
        self.database = database_service or DatabaseService()
        self.identifier_verifier = identifier_verifier
        self.initialize()

    def initialize(self):
        self.database.initialize()
        self.database.execute("""
            CREATE TABLE IF NOT EXISTS users (
                user_id TEXT PRIMARY KEY, full_name TEXT NOT NULL,
                username TEXT NOT NULL UNIQUE, email TEXT NOT NULL,
                phone TEXT NOT NULL DEFAULT '', password TEXT,
                password_hash TEXT, role TEXT NOT NULL DEFAULT 'USER',
                status TEXT NOT NULL DEFAULT 'ACTIVE',
                phone_no TEXT NOT NULL DEFAULT '', mobile_no TEXT NOT NULL DEFAULT '',
                whatsapp_no TEXT NOT NULL DEFAULT ''
            )
        """)
        columns = {row["name"] for row in self.database.fetchall("PRAGMA table_info(users)")}
        for column in ("phone_no", "mobile_no", "whatsapp_no"):
            if column not in columns:
                self.database.execute(f"ALTER TABLE users ADD COLUMN {column} TEXT NOT NULL DEFAULT ''")
        duplicate_email = self.database.fetchone(
            "SELECT LOWER(email) AS normalized_email FROM users GROUP BY LOWER(email) HAVING COUNT(*) > 1 LIMIT 1"
        )
        if duplicate_email:
            raise RuntimeError("Duplicate email addresses exist; resolve them before enabling the unique email constraint.")
        self.database.execute("CREATE UNIQUE INDEX IF NOT EXISTS ux_users_email_lower ON users(LOWER(email))")
        self._migrate_legacy_passwords()

    def _migrate_legacy_passwords(self):
        rows = self.database.fetchall("""
            SELECT user_id, password FROM users
            WHERE password IS NOT NULL AND password != ''
              AND (password_hash IS NULL OR password_hash = '')
        """)
        for row in rows:
            self.database.execute(
                "UPDATE users SET password_hash = ?, password = NULL WHERE user_id = ?",
                (self._hash_password(row["password"]), row["user_id"]),
            )

    @classmethod
    def _hash_password(cls, password: str) -> str:
        if not password:
            raise ValueError("Password is required.")
        salt = secrets.token_bytes(cls.PASSWORD_SALT_BYTES)
        key = hashlib.pbkdf2_hmac("sha256", password.encode("utf-8"), salt, cls.PASSWORD_ITERATIONS)
        return f"pbkdf2_sha256${cls.PASSWORD_ITERATIONS}${salt.hex()}${key.hex()}"

    @classmethod
    def _verify_password_hash(cls, password: str, stored_hash: str) -> bool:
        try:
            algorithm, iterations, salt_hex, hash_hex = stored_hash.split("$")
            if algorithm != "pbkdf2_sha256":
                return False
            actual = hashlib.pbkdf2_hmac("sha256", password.encode("utf-8"), bytes.fromhex(salt_hex), int(iterations))
            return hmac.compare_digest(actual, bytes.fromhex(hash_hex))
        except (ValueError, TypeError):
            return False

    @staticmethod
    def _generate_user_id() -> str:
        return IdentityGenerator.generate_user_id()

    @staticmethod
    def _generate_username() -> str:
        return f"USR_{secrets.token_hex(6).upper()}"

    def create_user(self, full_name: str, username: str = "", email: str = "", phone: str = "",
                    password: str = "", role: str = "USER", status: str = "ACTIVE",
                    user_id: Optional[str] = None, phone_no: str = "", mobile_no: str = "",
                    whatsapp_no: str = "") -> User:
        full_name, username, email = full_name.strip(), username.strip(), email.strip().lower()
        phone, phone_no, mobile_no, whatsapp_no = phone.strip(), phone_no.strip(), mobile_no.strip(), whatsapp_no.strip()
        role, status = role.strip().upper(), status.strip().upper()
        if not full_name or not email or not password:
            raise ValueError("Full name, email and password are required.")
        username = username or self._generate_username()
        if self.search_user_by_username(username):
            raise ValueError("Username already exists.")
        if self.database.fetchone("SELECT user_id FROM users WHERE LOWER(email) = ?", (email,)):
            raise ValueError("Email already exists.")
        if role not in {"USER", "ADMIN", "MANAGER", "OWNER"}:
            raise ValueError("Invalid user role.")
        if status not in {"ACTIVE", "INACTIVE", "BLOCKED", "DELETED"}:
            raise ValueError("Invalid user status.")
        if user_id:
            final_user_id = user_id.strip().upper()
            if not re.fullmatch(r"USR-[0-9A-F]{16}", final_user_id):
                raise ValueError("User ID must use USR- followed by 16 hexadecimal characters.")
            if self.get_user(final_user_id):
                raise ValueError("User ID already exists.")
        else:
            for _ in range(100):
                final_user_id = self._generate_user_id()
                if self.get_user(final_user_id) is None:
                    break
            else:
                raise RuntimeError("Unable to generate a unique User ID after 100 attempts.")
        user = User(user_id=final_user_id, full_name=full_name, email=email, username=username,
                    phone=phone, phone_no=phone_no, mobile_no=mobile_no, whatsapp_no=whatsapp_no,
                    role=role, status=status)
        user._password_hash = self._hash_password(password)
        return user

    def save_user(self, user: User):
        password_hash = getattr(user, "_password_hash", None)
        if not password_hash:
            raise ValueError("Password hash is missing.")
        self.database.execute("""
            INSERT INTO users (user_id, full_name, username, email, phone, password,
                password_hash, role, status, phone_no, mobile_no, whatsapp_no)
            VALUES (?, ?, ?, ?, ?, NULL, ?, ?, ?, ?, ?, ?)
        """, (user.user_id, user.full_name, user.username, user.email, user.phone,
              password_hash, user.role, user.status, user.phone_no, user.mobile_no, user.whatsapp_no))
        return user

    def get_user(self, user_id: str) -> Optional[User]:
        return self._row_to_user(self.database.fetchone("SELECT * FROM users WHERE user_id = ?", (user_id,)))

    @staticmethod
    def _row_to_user(row) -> Optional[User]:
        if row is None:
            return None
        keys = row.keys()
        return User(user_id=row["user_id"], full_name=row["full_name"], email=row["email"],
                    username=row["username"] or "", phone=row["phone"] or "",
                    phone_no=row["phone_no"] if "phone_no" in keys else "",
                    mobile_no=row["mobile_no"] if "mobile_no" in keys else "",
                    whatsapp_no=row["whatsapp_no"] if "whatsapp_no" in keys else "",
                    role=row["role"], status=row["status"])

    def update_user(self, user_id: str, full_name: Optional[str] = None, username: Optional[str] = None,
                    email: Optional[str] = None, phone: Optional[str] = None, password: Optional[str] = None,
                    role: Optional[str] = None, status: Optional[str] = None, phone_no: Optional[str] = None,
                    mobile_no: Optional[str] = None, whatsapp_no: Optional[str] = None) -> Optional[User]:
        current = self.get_user(user_id)
        if current is None:
            return None
        if username is not None and username.strip() != current.username:
            raise ValueError("Use update_verified_identifiers(); username changes require a verified identity-change receipt.")
        if email is not None and email.strip().lower() != current.email.lower():
            raise ValueError("Use update_verified_identifiers(); email changes require verification of the new email address.")
        values = {
            "full_name": full_name.strip() if full_name is not None else current.full_name,
            "phone": phone.strip() if phone is not None else current.phone,
            "phone_no": phone_no.strip() if phone_no is not None else current.phone_no,
            "mobile_no": mobile_no.strip() if mobile_no is not None else current.mobile_no,
            "whatsapp_no": whatsapp_no.strip() if whatsapp_no is not None else current.whatsapp_no,
            "role": role.strip().upper() if role is not None else current.role,
            "status": status.strip().upper() if status is not None else current.status,
        }
        if not values["full_name"] or values["role"] not in {"USER", "ADMIN", "MANAGER", "OWNER"}:
            raise ValueError("Invalid user update.")
        if values["status"] not in {"ACTIVE", "INACTIVE", "BLOCKED", "DELETED"}:
            raise ValueError("Invalid user status.")
        self.database.execute("""
            UPDATE users SET full_name=?, phone=?, phone_no=?, mobile_no=?, whatsapp_no=?, role=?, status=?
            WHERE user_id=?
        """, (values["full_name"], values["phone"], values["phone_no"], values["mobile_no"],
              values["whatsapp_no"], values["role"], values["status"], user_id))
        if password is not None:
            if not password:
                raise ValueError("Password cannot be empty.")
            self.database.execute("UPDATE users SET password_hash=?, password=NULL WHERE user_id=?",
                                  (self._hash_password(password), user_id))
        return self.get_user(user_id)

    def update_verified_identifiers(self, user_id: str, *, verification_receipt: str,
                                    username: Optional[str] = None, email: Optional[str] = None) -> Optional[User]:
        current = self.get_user(user_id)
        if current is None:
            return None
        if not verification_receipt or self.identifier_verifier is None:
            raise PermissionError("Identifier changes are disabled until contact verification is connected.")
        changes = {}
        if username is not None:
            value = username.strip()
            if not re.fullmatch(r"[A-Za-z0-9._]{3,50}", value):
                raise ValueError("Username must contain 3 to 50 letters, numbers, dots or underscores.")
            changes["username"] = value
        if email is not None:
            value = email.strip().lower()
            if not re.fullmatch(r"[^@\s]+@[^@\s]+\.[^@\s]+", value):
                raise ValueError("Invalid email address.")
            changes["email"] = value
        if not changes:
            raise ValueError("Provide a new username or email address.")
        for field, value in changes.items():
            exists = self.database.fetchone(
                f"SELECT user_id FROM users WHERE LOWER({field})=LOWER(?) AND user_id!=? LIMIT 1",
                (value, user_id))
            if exists:
                raise ValueError(f"{field.title()} already exists.")
        assignments = ", ".join(f"{field}=?" for field in changes)
        self.database.begin()
        try:
            if not self.identifier_verifier(user_id, changes.copy(), verification_receipt):
                raise PermissionError("The identity-change verification receipt is invalid, expired, or already used.")
            self.database.execute(f"UPDATE users SET {assignments} WHERE user_id=?",
                                  (*changes.values(), user_id))
            self.database.commit()
        except Exception:
            self.database.rollback()
            raise
        return self.get_user(user_id)

    def delete_user(self, user_id: str) -> bool:
        if self.get_user(user_id) is None:
            return False
        self.database.execute("DELETE FROM users WHERE user_id=?", (user_id,))
        return True

    def get_all_users(self) -> list[User]:
        return [self._row_to_user(row) for row in self.database.fetchall("SELECT * FROM users ORDER BY rowid DESC")]

    def search_user_by_username(self, username: str) -> Optional[User]:
        return self._row_to_user(self.database.fetchone("SELECT * FROM users WHERE username=?", (username,)))

    def search_user_by_email(self, email: str) -> Optional[User]:
        return self._row_to_user(self.database.fetchone("SELECT * FROM users WHERE LOWER(email)=?", (email.strip().lower(),)))

    def verify_user_password(self, username: str, password: str) -> bool:
        row = self.database.fetchone("SELECT password_hash, status FROM users WHERE username=?", (username,))
        if row is None or row["status"] != "ACTIVE" or not row["password_hash"]:
            return False
        return self._verify_password_hash(password, row["password_hash"])


__all__ = ["UserService"]
