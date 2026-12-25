"""SUPREMESETUHUB identity-gate foundation.

One central database; one main identity and four logical brand gates.
This class validates identity selection and constructs safe scope predicates.
Authentication and role authorization must be performed by the host app.
"""

from __future__ import annotations

import re
from typing import TypedDict


class IdentityScope(TypedDict):
    sql: str
    params: dict[str, str]


class SupremeIdentityGate:
    MAIN = "SUPREMESETUHUB"

    GATES = (
        "RAJESHKHANDELWALOFFICIAL",
        "RAJESHKHANDELWAL",
        "DRRAJESHKHANDELWALIBCOFFICIAL",
        "DRRAJESHKHANDELWALIBC",
    )

    ALL = (
        MAIN,
        "RAJESHKHANDELWALOFFICIAL",
        "RAJESHKHANDELWAL",
        "DRRAJESHKHANDELWALIBCOFFICIAL",
        "DRRAJESHKHANDELWALIBC",
    )

    @classmethod
    def normalize(cls, identity_code: str) -> str:
        code = identity_code.strip().upper()
        if code not in cls.ALL:
            raise ValueError("Unknown SUPREMESETUHUB identity.")
        return code

    @classmethod
    def scope(
        cls, identity_code: str, column: str = "identity_code"
    ) -> IdentityScope:
        if not re.fullmatch(r"[A-Za-z_][A-Za-z0-9_]*", column):
            raise ValueError("Unsafe scope column.")
        return {
            "sql": f"{column} = :identity_code",
            "params": {"identity_code": cls.normalize(identity_code)},
        }

    @classmethod
    def assert_same_identity(cls, requested: str, active: str) -> None:
        if cls.normalize(requested) != cls.normalize(active):
            raise RuntimeError("Cross-identity access is denied.")
