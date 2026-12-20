"""Persistent membership service."""
from __future__ import annotations
from uuid import uuid4
from backend.database.service import DatabaseService
from .model import Membership

class MembershipService:
    def __init__(self, database: DatabaseService | None = None):
        self.database = database or DatabaseService()

    def initialize(self):
        self.database.initialize()
        self.database.execute("""CREATE TABLE IF NOT EXISTS memberships (
            membership_id TEXT PRIMARY KEY, member_id TEXT NOT NULL,
            organization_id TEXT NOT NULL, team_id TEXT NOT NULL DEFAULT '',
            role_id TEXT NOT NULL DEFAULT '', membership_type TEXT NOT NULL DEFAULT 'STANDARD',
            status TEXT NOT NULL DEFAULT 'ACTIVE', joined_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
            expires_at TEXT, created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
            updated_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP)""")
        self.database.execute("""CREATE INDEX IF NOT EXISTS idx_memberships_member
            ON memberships(member_id, organization_id)""")
        return {"service":"memberships","status":"READY"}

    @staticmethod
    def _from_row(row):
        return None if row is None else Membership(**{k:row[k] for k in (
            "membership_id","member_id","organization_id","team_id","role_id",
            "membership_type","status","joined_at","expires_at")})

    def create(self, member_id: str, organization_id: str, team_id: str = "",
               role_id: str = "", membership_type: str = "STANDARD",
               status: str = "ACTIVE", expires_at: str | None = None,
               membership_id: str | None = None):
        self.initialize()
        if not member_id.strip() or not organization_id.strip():
            raise ValueError("member_id and organization_id are required")
        item=Membership(membership_id or str(uuid4()),member_id.strip(),organization_id.strip(),
                        team_id.strip(),role_id.strip(),membership_type.strip().upper(),
                        status.strip().upper())
        self.database.execute("""INSERT INTO memberships
            (membership_id,member_id,organization_id,team_id,role_id,membership_type,status,expires_at)
            VALUES (?,?,?,?,?,?,?,?)""",
            (item.membership_id,item.member_id,item.organization_id,item.team_id,item.role_id,
             item.membership_type,item.status,expires_at))
        return self.get(item.membership_id)

    def get(self, membership_id: str):
        self.initialize()
        return self._from_row(self.database.fetchone("SELECT * FROM memberships WHERE membership_id=?", (membership_id,)))

    def list(self, member_id: str | None = None, organization_id: str | None = None, status: str | None = None):
        self.initialize()
        query,params="SELECT * FROM memberships WHERE 1=1",[]
        for col,val in (("member_id",member_id),("organization_id",organization_id),("status",status.upper() if status else None)):
            if val: query += f" AND {col}=?"; params.append(val)
        query += " ORDER BY joined_at DESC"
        return [self._from_row(row) for row in self.database.fetchall(query,params)]

    def update_status(self, membership_id: str, status: str):
        self.initialize()
        cur=self.database.execute("UPDATE memberships SET status=?,updated_at=CURRENT_TIMESTAMP WHERE membership_id=?",
                                  (status.strip().upper(),membership_id))
        return self.get(membership_id) if cur.rowcount else None

    def delete(self, membership_id: str):
        self.initialize()
        return self.database.execute("DELETE FROM memberships WHERE membership_id=?",(membership_id,)).rowcount > 0
