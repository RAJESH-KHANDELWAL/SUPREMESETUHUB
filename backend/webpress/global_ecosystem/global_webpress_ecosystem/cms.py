"""Local content repository; caller must enforce authorization."""
import sqlite3
from contextlib import closing

class ContentRepository:
    def __init__(self, path):
        self.path = path
        with closing(sqlite3.connect(path)) as db, db:
            db.execute("CREATE TABLE IF NOT EXISTS content (id INTEGER PRIMARY KEY, slug TEXT UNIQUE NOT NULL, kind TEXT NOT NULL CHECK(kind IN ('page','post')), title TEXT NOT NULL, body TEXT NOT NULL, status TEXT NOT NULL DEFAULT 'draft' CHECK(status IN ('draft','published')))")

    def create(self, slug, kind, title, body):
        if kind not in ('page', 'post') or not isinstance(slug, str) or not slug or not all(c.isascii() and (c.isalnum() or c == '-') for c in slug) or not isinstance(title, str) or not title.strip() or not isinstance(body, str):
            raise ValueError("Invalid content")
        with closing(sqlite3.connect(self.path)) as db, db:
            return db.execute("INSERT INTO content(slug,kind,title,body) VALUES(?,?,?,?)", (slug,kind,title,body)).lastrowid

    def publish(self, content_id):
        with closing(sqlite3.connect(self.path)) as db, db:
            return db.execute("UPDATE content SET status='published' WHERE id=?", (content_id,)).rowcount == 1

    def get_public(self, slug):
        with closing(sqlite3.connect(self.path)) as db:
            db.row_factory = sqlite3.Row
            row = db.execute("SELECT slug,kind,title,body FROM content WHERE slug=? AND status='published'", (slug,)).fetchone()
            return dict(row) if row else None
