"""Persistent team domain service."""
from __future__ import annotations
from uuid import uuid4
from backend.database.service import DatabaseService
from .model import Team

class TeamService:
    def __init__(self, database: DatabaseService | None = None):
        self.database = database or DatabaseService()

    def initialize(self):
        self.database.initialize()
        self.database.execute("""
            CREATE TABLE IF NOT EXISTS teams (
                team_id TEXT PRIMARY KEY, team_name TEXT NOT NULL,
                display_name TEXT NOT NULL, organization_id TEXT NOT NULL,
                team_leader_id TEXT NOT NULL DEFAULT '', description TEXT NOT NULL DEFAULT '',
                status TEXT NOT NULL DEFAULT 'ACTIVE',
                created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
                updated_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
            )
        """)
        return {"service": "teams", "status": "READY"}

    @staticmethod
    def _from_row(row):
        return None if row is None else Team(**{k: row[k] for k in (
            "team_id", "team_name", "display_name", "organization_id",
            "team_leader_id", "description", "status")})

    def create(self, team_name: str, display_name: str, organization_id: str,
               team_leader_id: str = "", description: str = "", status: str = "ACTIVE",
               team_id: str | None = None):
        self.initialize()
        if not str(team_name).strip() or not str(organization_id).strip():
            raise ValueError("team_name and organization_id are required")
        team = Team(team_id or str(uuid4()), team_name.strip(), display_name.strip() or team_name.strip(),
                    organization_id.strip(), team_leader_id.strip(), description, status.upper())
        self.database.execute("""INSERT INTO teams
            (team_id,team_name,display_name,organization_id,team_leader_id,description,status)
            VALUES (?,?,?,?,?,?,?)""",
            (team.team_id,team.team_name,team.display_name,team.organization_id,
             team.team_leader_id,team.description,team.status))
        return team

    def get(self, team_id: str):
        self.initialize()
        return self._from_row(self.database.fetchone("SELECT * FROM teams WHERE team_id=?", (team_id,)))

    def list(self, organization_id: str | None = None, status: str | None = None):
        self.initialize()
        query, params = "SELECT * FROM teams WHERE 1=1", []
        if organization_id:
            query += " AND organization_id=?"; params.append(organization_id)
        if status:
            query += " AND status=?"; params.append(status.upper())
        query += " ORDER BY team_name"
        return [self._from_row(row) for row in self.database.fetchall(query, params)]

    def update(self, team_id: str, **values):
        allowed = {"team_name","display_name","organization_id","team_leader_id","description","status"}
        updates = {k:v for k,v in values.items() if k in allowed and v is not None}
        if not updates: return self.get(team_id)
        if "status" in updates: updates["status"] = str(updates["status"]).upper()
        updates["updated_at"] = None
        assignments = [f"{k}=CURRENT_TIMESTAMP" if k=="updated_at" else f"{k}=?" for k in updates]
        params = [v for k,v in updates.items() if k!="updated_at"] + [team_id]
        self.initialize()
        cur = self.database.execute(f"UPDATE teams SET {','.join(assignments)} WHERE team_id=?", params)
        return self.get(team_id) if cur.rowcount else None

    def delete(self, team_id: str) -> bool:
        self.initialize()
        return self.database.execute("DELETE FROM teams WHERE team_id=?", (team_id,)).rowcount > 0

    def search(self, query: str):
        self.initialize()
        term = f"%{query.strip()}%"
        rows = self.database.fetchall("""SELECT * FROM teams WHERE team_name LIKE ?
            OR display_name LIKE ? OR organization_id LIKE ? ORDER BY team_name""", (term,term,term))
        return [self._from_row(row) for row in rows]
