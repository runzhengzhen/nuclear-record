"""Check the explicit public-file allowlist and hashes without reading local data."""
import hashlib
import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
MANIFEST = "docs/public-files.json"


def verify():
    records = json.loads((ROOT / MANIFEST).read_text())["files"]
    expected = {row["path"] for row in records} | {MANIFEST}
    actual = {p.relative_to(ROOT).as_posix() for p in ROOT.rglob("*")
              if p.is_file() and not {".git", "__pycache__"}.intersection(p.relative_to(ROOT).parts)}
    assert actual == expected, {"unlisted": sorted(actual - expected), "missing": sorted(expected - actual)}
    for row in records:
        path = Path(row["path"])
        assert not {"research-materials", "local-data", "private-backups"}.intersection(path.parts), path
        assert path.suffix.lower() not in {".xlsx", ".xls", ".sqlite", ".jsonl", ".zst", ".gz", ".zip", ".pdf", ".docx"}, path
        assert hashlib.sha256((ROOT / path).read_bytes()).hexdigest() == row["sha256"], path
    print(f"Verified {len(expected)} explicitly listed public files; no project data directory or archive")


if __name__ == "__main__":
    verify()
