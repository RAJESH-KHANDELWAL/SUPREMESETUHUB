"""Content-addressed local object storage adapter."""
import hashlib
from pathlib import Path

class FileObjectStore:
    def __init__(self, root: str | Path) -> None:
        self.root = Path(root).resolve()
        self.root.mkdir(parents=True, exist_ok=True)

    def put_bytes(self, key: str, content: bytes) -> dict[str, str | int]:
        if not key or "/" in key or "\\" in key or key in {".", ".."}:
            raise ValueError("INVALID_OBJECT_KEY")
        digest = hashlib.sha256(content).hexdigest()
        path = self.root / f"{digest}-{key}"
        path.write_bytes(content)
        return {"key": key, "sha256": digest, "bytes": len(content), "path": str(path)}
