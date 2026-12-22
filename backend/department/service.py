"""Persistent organization department service."""
from __future__ import annotations
from uuid import uuid4
from backend.database.service import DatabaseService
from .model import Department

class DepartmentService:
    def __init__(self, database: DatabaseService | None = None):
        self.database = database or DatabaseService()

    def initialize(self):
        self.database.initialize()
        self.database.execute("""CREATE TABLE IF NOT EXISTS departments (
            department_id TEXT PRIMARY KEY, organization_id TEXT NOT NULL,
            department_name TEXT NOT NULL, display_name TEXT NOT NULL DEFAULT '',
            parent_department_id TEXT NOT NULL DEFAULT '', department_head_id TEXT NOT NULL DEFAULT '',
            description TEXT NOT NULL DEFAULT '', status TEXT NOT NULL DEFAULT 'ACTIVE',
            created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
            updated_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP)""")
        self.database.execute("""CREATE INDEX IF NOT EXISTS idx_departments_org
            ON departments(organization_id, department_name)""")
        return {"service":"departments","status":"READY"}

    @staticmethod
    def _from_row(row):
        return None if row is None else Department(**{k:row[k] for k in (
            "department_id","organization_id","department_name","display_name",
            "parent_department_id","department_head_id","description","status")})

    def create(self, organization_id: str, department_name: str, display_name: str = "",
               parent_department_id: str = "", department_head_id: str = "",
               description: str = "", status: str = "ACTIVE", department_id: str | None = None):
        self.initialize()
        if not organization_id.strip() or not department_name.strip():
            raise ValueError("organization_id and department_name are required")
        item=Department(department_id or str(uuid4()),organization_id.strip(),department_name.strip(),
                        display_name.strip() or department_name.strip(),parent_department_id.strip(),
                        department_head_id.strip(),description,status.strip().upper())
        self.database.execute("""INSERT INTO departments
            (department_id,organization_id,department_name,display_name,parent_department_id,
             department_head_id,description,status) VALUES (?,?,?,?,?,?,?,?)""",
            (item.department_id,item.organization_id,item.department_name,item.display_name,
             item.parent_department_id,item.department_head_id,item.description,item.status))
        return self.get(item.department_id)

    def get(self, department_id: str):
        self.initialize()
        return self._from_row(self.database.fetchone("SELECT * FROM departments WHERE department_id=?",(department_id,)))

    def list(self, organization_id: str | None = None, status: str | None = None):
        self.initialize()
        query,params="SELECT * FROM departments WHERE 1=1",[]
        if organization_id: query+=" AND organization_id=?"; params.append(organization_id)
        if status: query+=" AND status=?"; params.append(status.upper())
        query+=" ORDER BY department_name"
        return [self._from_row(row) for row in self.database.fetchall(query,params)]

    def update(self, department_id: str, **values):
        allowed={"department_name","display_name","parent_department_id","department_head_id","description","status"}
        updates={k:v for k,v in values.items() if k in allowed and v is not None}
        if not updates: return self.get(department_id)
        if "status" in updates: updates["status"]=str(updates["status"]).upper()
        self.initialize()
        updates["updated_at"]=None
        assignments=[f"{k}=CURRENT_TIMESTAMP" if k=="updated_at" else f"{k}=?" for k in updates]
        params=[v for k,v in updates.items() if k!="updated_at"]+[department_id]
        cur=self.database.execute(f"UPDATE departments SET {','.join(assignments)} WHERE department_id=?",params)
        return self.get(department_id) if cur.rowcount else None

    def delete(self, department_id: str):
        self.initialize()
        return self.database.execute("DELETE FROM departments WHERE department_id=?",(department_id,)).rowcount > 0

    def search(self, query: str):
        self.initialize()
        term=f"%{query.strip()}%"
        rows=self.database.fetchall("""SELECT * FROM departments WHERE department_name LIKE ?
            OR display_name LIKE ? OR organization_id LIKE ? ORDER BY department_name""",(term,term,term))
        return [self._from_row(row) for row in rows]
