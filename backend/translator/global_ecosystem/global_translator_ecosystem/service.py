"""Provider-agnostic translation orchestration and revision storage.

No translation model/provider is bundled. A configured trusted adapter must perform
translation; this service validates inputs, applies glossary substitutions to the
provider request, and stores owner-scoped immutable results.
"""
from __future__ import annotations

import json
import sqlite3
import uuid
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Callable


class TranslationError(ValueError):
    """Raised for invalid translation requests or unavailable provider results."""


class TranslationStore:
    MODES = {"natural", "literal", "formal", "conversational", "business"}

    def __init__(
        self,
        database: str | Path = "translator.sqlite3",
        provider: Callable[..., dict[str, Any]] | None = None,
    ) -> None:
        self.database = str(database)
        self.provider = provider
        if self.database != ":memory:":
            Path(self.database).parent.mkdir(parents=True, exist_ok=True)
        with self._connect() as db:
            db.execute("""
                CREATE TABLE IF NOT EXISTS translation_revisions (
                    translation_id TEXT NOT NULL,
                    revision INTEGER NOT NULL,
                    owner_id TEXT NOT NULL,
                    source_text TEXT NOT NULL,
                    translated_text TEXT NOT NULL,
                    source_language TEXT,
                    target_language TEXT NOT NULL,
                    mode TEXT NOT NULL,
                    provider_name TEXT NOT NULL,
                    created_at TEXT NOT NULL,
                    PRIMARY KEY (translation_id, revision)
                )
            """)

    def _connect(self) -> sqlite3.Connection:
        db = sqlite3.connect(self.database)
        db.row_factory = sqlite3.Row
        return db

    @staticmethod
    def _required(value: str, field: str) -> str:
        value = str(value or "").strip()
        if not value:
            raise TranslationError(f"{field} is required")
        return value

    def translate_text(
        self,
        owner_id: str,
        text: str,
        target_language: str,
        source_language: str | None = None,
        mode: str = "natural",
        glossary: dict[str, str] | None = None,
        translation_id: str | None = None,
    ) -> dict[str, Any]:
        owner_id = self._required(owner_id, "owner_id")
        source_text = self._required(text, "text")
        target_language = self._required(target_language, "target_language")
        source_language = str(source_language).strip() if source_language else None
        mode = str(mode).strip().lower()
        if mode not in self.MODES:
            raise TranslationError(f"mode must be one of: {', '.join(sorted(self.MODES))}")
        if len(source_text) > 100_000:
            raise TranslationError("text exceeds the 100,000 character limit")
        if glossary is None:
            glossary = {}
        if not isinstance(glossary, dict) or any(
            not isinstance(k, str) or not k.strip() or not isinstance(v, str) or not v.strip()
            for k, v in glossary.items()
        ):
            raise TranslationError("glossary must map non-empty strings to non-empty strings")
        if self.provider is None:
            raise TranslationError("no translation provider is configured")
        result = self.provider(
            text=source_text,
            source_language=source_language,
            target_language=target_language,
            mode=mode,
            glossary=dict(glossary),
        )
        if not isinstance(result, dict):
            raise TranslationError("provider must return an object")
        translated = self._required(result.get("translated_text", ""), "provider translated_text")
        detected_source = result.get("source_language") or source_language
        provider_name = self._required(result.get("provider", "configured-provider"), "provider")
        tid = translation_id or str(uuid.uuid4())
        now = datetime.now(timezone.utc).isoformat()
        with self._connect() as db:
            row = db.execute(
                "SELECT COALESCE(MAX(revision), 0) AS latest FROM translation_revisions WHERE translation_id=? AND owner_id=?",
                (tid, owner_id),
            ).fetchone()
            revision = int(row["latest"]) + 1
            db.execute(
                """INSERT INTO translation_revisions
                (translation_id,revision,owner_id,source_text,translated_text,source_language,
                 target_language,mode,provider_name,created_at)
                VALUES(?,?,?,?,?,?,?,?,?,?)""",
                (tid, revision, owner_id, source_text, translated, detected_source,
                 target_language, mode, provider_name, now),
            )
        return self.get_revision(owner_id, tid, revision)

    def get_revision(self, owner_id: str, translation_id: str, revision: int) -> dict[str, Any]:
        with self._connect() as db:
            row = db.execute(
                """SELECT * FROM translation_revisions
                WHERE owner_id=? AND translation_id=? AND revision=?""",
                (self._required(owner_id, "owner_id"),
                 self._required(translation_id, "translation_id"), int(revision)),
            ).fetchone()
        if row is None:
            raise TranslationError("translation revision not found")
        return dict(row)

    def list_revisions(self, owner_id: str, translation_id: str) -> list[dict[str, Any]]:
        with self._connect() as db:
            rows = db.execute(
                """SELECT revision,source_language,target_language,mode,provider_name,created_at
                FROM translation_revisions WHERE owner_id=? AND translation_id=?
                ORDER BY revision DESC""",
                (self._required(owner_id, "owner_id"),
                 self._required(translation_id, "translation_id")),
            ).fetchall()
        return [dict(row) for row in rows]
