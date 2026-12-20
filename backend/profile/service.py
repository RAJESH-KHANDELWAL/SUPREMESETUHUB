"""Profile persistence and management service."""

import json
from datetime import datetime, timezone
from typing import Optional

from backend.database.service import DatabaseService
from backend.profiles.model import Profile


class ProfileService:
    """Manage multiple profiles for master identities."""

    PROFILE_TYPES = {
        "PERSONAL",
        "FAMILY",
        "STUDENT",
        "PROFESSIONAL",
        "EMPLOYEE",
        "FREELANCER",
        "BUSINESS",
        "COMPANY",
        "ORGANIZATION",
        "SHOP",
        "FARM",
        "SERVICE_PROVIDER",
        "CREATOR",
        "NON_PROFIT",
    }

    def __init__(self):
        self.database_service = DatabaseService()
        self.initialize()

    def initialize(self):
        self.database_service.initialize()

        self.database_service.execute(
            """
            CREATE TABLE IF NOT EXISTS profiles (
                profile_id TEXT PRIMARY KEY,
                master_id TEXT NOT NULL,
                profile_type TEXT NOT NULL,
                profile_name TEXT NOT NULL,
                display_name TEXT NOT NULL DEFAULT '',
                description TEXT NOT NULL DEFAULT '',
                language TEXT NOT NULL DEFAULT 'en',
                country TEXT NOT NULL DEFAULT '',
                state TEXT NOT NULL DEFAULT '',
                city TEXT NOT NULL DEFAULT '',
                verified INTEGER NOT NULL DEFAULT 0,
                status TEXT NOT NULL DEFAULT 'ACTIVE',
                metadata TEXT NOT NULL DEFAULT '{}',
                created_at TEXT NOT NULL,
                updated_at TEXT NOT NULL
            )
            """
        )

        return {
            "success": True,
            "message": "Profile storage initialized",
        }

    def create_profile(
        self,
        profile_id: str,
        master_id: str,
        profile_type: str,
        profile_name: str,
        display_name: str = "",
        description: str = "",
        language: str = "en",
        country: str = "",
        state: str = "",
        city: str = "",
        verified: bool = False,
        status: str = "ACTIVE",
        metadata: Optional[dict] = None,
    ) -> Profile:

        normalized_type = profile_type.strip().upper()

        if normalized_type not in self.PROFILE_TYPES:
            raise ValueError(
                f"Unsupported profile type: {normalized_type}"
            )

        now = datetime.now(timezone.utc).isoformat()

        profile = Profile(
            profile_id=profile_id,
            master_id=master_id,
            profile_type=normalized_type,
            profile_name=profile_name,
            display_name=display_name,
            description=description,
            language=language,
            country=country,
            state=state,
            city=city,
            verified=verified,
            status=status,
            metadata=metadata or {},
            created_at=now,
            updated_at=now,
        )

        self.database_service.execute(
            """
            INSERT INTO profiles (
                profile_id,
                master_id,
                profile_type,
                profile_name,
                display_name,
                description,
                language,
                country,
                state,
                city,
                verified,
                status,
                metadata,
                created_at,
                updated_at
            )
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            """,
            (
                profile.profile_id,
                profile.master_id,
                profile.profile_type,
                profile.profile_name,
                profile.display_name,
                profile.description,
                profile.language,
                profile.country,
                profile.state,
                profile.city,
                int(profile.verified),
                profile.status,
                json.dumps(profile.metadata),
                profile.created_at,
                profile.updated_at,
            ),
        )

        return profile

    def _row_to_profile(self, row) -> Profile:
        try:
            metadata = json.loads(row["metadata"])
        except (TypeError, json.JSONDecodeError):
            metadata = {}

        return Profile(
            profile_id=row["profile_id"],
            master_id=row["master_id"],
            profile_type=row["profile_type"],
            profile_name=row["profile_name"],
            display_name=row["display_name"],
            description=row["description"],
            language=row["language"],
            country=row["country"],
            state=row["state"],
            city=row["city"],
            verified=bool(row["verified"]),
            status=row["status"],
            metadata=metadata,
            created_at=row["created_at"],
            updated_at=row["updated_at"],
        )

    def get_profile(
        self,
        profile_id: str,
    ) -> Optional[Profile]:

        row = self.database_service.fetchone(
            """
            SELECT *
            FROM profiles
            WHERE profile_id = ?
            """,
            (profile_id,),
        )

        if row is None:
            return None

        return self._row_to_profile(row)

    def get_profiles_for_identity(
        self,
        master_id: str,
    ) -> list[Profile]:

        rows = self.database_service.fetchall(
            """
            SELECT *
            FROM profiles
            WHERE master_id = ?
            ORDER BY created_at DESC
            """,
            (master_id,),
        )

        return [
            self._row_to_profile(row)
            for row in rows
        ]

    def get_profiles_by_type(
        self,
        profile_type: str,
    ) -> list[Profile]:

        normalized_type = profile_type.strip().upper()

        rows = self.database_service.fetchall(
            """
            SELECT *
            FROM profiles
            WHERE profile_type = ?
            ORDER BY created_at DESC
            """,
            (normalized_type,),
        )

        return [
            self._row_to_profile(row)
            for row in rows
        ]

    def update_status(
        self,
        profile_id: str,
        status: str,
    ) -> Optional[Profile]:

        profile = self.get_profile(profile_id)

        if profile is None:
            return None

        now = datetime.now(timezone.utc).isoformat()

        self.database_service.execute(
            """
            UPDATE profiles
            SET status = ?, updated_at = ?
            WHERE profile_id = ?
            """,
            (
                status,
                now,
                profile_id,
            ),
        )

        return self.get_profile(profile_id)


    def list_profiles(
        self,
        master_id: Optional[str] = None,
        profile_type: Optional[str] = None,
        status: Optional[str] = None,
    ) -> list[Profile]:
        """List profiles using optional identity, category, and status filters."""
        clauses = []
        parameters = []
        if master_id is not None:
            clauses.append("master_id = ?")
            parameters.append(master_id)
        if profile_type is not None:
            normalized_type = profile_type.strip().upper()
            if normalized_type not in self.PROFILE_TYPES:
                raise ValueError(f"Unsupported profile type: {normalized_type}")
            clauses.append("profile_type = ?")
            parameters.append(normalized_type)
        if status is not None:
            clauses.append("status = ?")
            parameters.append(status.strip().upper())
        where = (" WHERE " + " AND ".join(clauses)) if clauses else ""
        rows = self.database_service.fetchall(
            "SELECT * FROM profiles" + where + " ORDER BY created_at DESC",
            parameters,
        )
        return [self._row_to_profile(row) for row in rows]

    def update_profile(
        self,
        profile_id: str,
        updates: dict,
    ) -> Optional[Profile]:
        """Update only explicitly supported profile fields."""
        if not isinstance(updates, dict):
            raise TypeError("updates must be a dictionary")
        allowed = {
            "profile_type", "profile_name", "display_name", "description",
            "language", "country", "state", "city", "verified", "status", "metadata",
        }
        clean = {key: value for key, value in updates.items() if key in allowed and value is not None}
        if not clean:
            return self.get_profile(profile_id)
        if "profile_type" in clean:
            normalized_type = str(clean["profile_type"]).strip().upper()
            if normalized_type not in self.PROFILE_TYPES:
                raise ValueError(f"Unsupported profile type: {normalized_type}")
            clean["profile_type"] = normalized_type
        if "metadata" in clean:
            clean["metadata"] = json.dumps(clean["metadata"] or {})
        if "verified" in clean:
            clean["verified"] = int(bool(clean["verified"]))
        clean["updated_at"] = datetime.now(timezone.utc).isoformat()
        assignments = ", ".join(f"{key} = ?" for key in clean)
        values = list(clean.values()) + [profile_id]
        self.database_service.execute(
            f"UPDATE profiles SET {assignments} WHERE profile_id = ?",
            values,
        )
        return self.get_profile(profile_id)

    def delete_profile(self, profile_id: str) -> bool:
        """Delete one profile by its unique profile ID."""
        cursor = self.database_service.execute(
            "DELETE FROM profiles WHERE profile_id = ?",
            (profile_id,),
        )
        return cursor.rowcount > 0

    def profile_exists(self, profile_id: str) -> bool:
        """Return whether a profile ID exists."""
        row = self.database_service.fetchone(
            "SELECT 1 FROM profiles WHERE profile_id = ? LIMIT 1",
            (profile_id,),
        )
        return row is not None


__all__ = ["ProfileService"]
