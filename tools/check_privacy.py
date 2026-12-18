"""Conservative text checks for a public tree; results never print matched values.

This is a release aid, not proof that content or Git history is safe to publish.
Run verify_public_files.py as well, then review meaning and historical exposure.
"""
import argparse
import hashlib
import json
import re
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
RULES = {
    "personal_home_path": re.compile(r"/(?:Users|home)/[A-Za-z0-9_][A-Za-z0-9_.-]*(?:/|\b)"),
    "credential": re.compile(r"(?:gh[pousr]_[A-Za-z0-9]{20,}|github_pat_[A-Za-z0-9_]{20,}|sk-[A-Za-z0-9_-]{20,}|AKIA[A-Z0-9]{16}|-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----)"),
    "private_inventory": re.compile(r'"(?:private_audit_artifact_sha256|record_sha256|original_sha256s?|historical_audit_sha256|source_bytes_at_capture|wechat_message_rows|projection_threads_at_transaction)"\s*:'),
    "personal_contact": re.compile(r"(?<![\w.+-])([\w.+-]+)@([\w-]+(?:\.[\w-]+)+)"),
    "phone_candidate": re.compile(r"(?<![\w])(?:\+86[- ]?)?1[3-9]\d{9}(?![\w])"),
    "private_chat_id": re.compile(r"\bwxid_[A-Za-z0-9_-]{6,}\b"),
}
TEXT_SUFFIXES = {".md", ".json", ".py", ".jsx", ".jsxinc", ".swift", ".sh", ".cjs", ".mjs", ".yaml", ".yml", ".csv", ".svg", ".txt"}
# Visually reviewed, metadata-free display derivatives only. Original art and
# editable brand masters stay outside the public tree. Changed bytes require
# another visual review; adding a PNG elsewhere does not bypass the text gate.
REVIEWED_IMAGES = {
    "docs/assets/nuclear-record-features-zh.png": "25ac09c24439e7c6a1ceed33ca4a199a5e546ac387765b72dd9813291ccb9b07",
    "docs/assets/nuclear-record-features-en.png": "ac46b9d410c7b1ad6ecdde9b7b59a9ee8a96548a95df2f9c9091325877fccbf8",
    "docs/assets/nuclear-record-hero.png": "683339df71fcc00840324e82389c68ddc933820db1790dc273ff09f9b69015ab",
    "docs/assets/airport-public-transport.png": "bfb5d3deae2f8bdaebda355ce8176ffaeb39331d3b764e65e4fc72a6375d5dca",
    "docs/assets/airport-taxi-fare.png": "6964e68a18d68506bfae5d26bd5e7b29eb288262dc4a8e54848cc96b4e2eef84",
    "docs/assets/airport-transport-comparison.png": "35e0dcd75830435e3ca0a7fb8c13bef9395104c49eac9f83115dfb156e7495a9",
    "docs/assets/example-chart-branded.png": "59b839b2dc187cfe99bc8ec4891317fb66f041b2f8dfbc1111556bb62987fcf7",
}


def scan_text(text):
    findings = []
    for rule, pattern in RULES.items():
        for match in pattern.finditer(text):
            if rule == "personal_contact":
                domain = match.group(2).lower()
                if domain in {"example.com", "example.org", "example.net"} or domain.endswith(".example"):
                    continue
            findings.append({"rule": rule, "line": text.count("\n", 0, match.start()) + 1})
    return findings


def scan_tree(root):
    root = Path(root)
    findings = []
    for path in sorted(root.rglob("*")):
        relative = path.relative_to(root)
        if any(part in {".git", "__pycache__", "node_modules", ".venv"} for part in relative.parts):
            continue
        if path.is_symlink():
            findings.append({"path": relative.as_posix(), "rule": "symlink_requires_review"})
            continue
        if not path.is_file():
            continue
        if relative.as_posix() in REVIEWED_IMAGES:
            if hashlib.sha256(path.read_bytes()).hexdigest() != REVIEWED_IMAGES[relative.as_posix()]:
                findings.append({"path": relative.as_posix(), "rule": "image_requires_review"})
            continue
        if path.suffix not in TEXT_SUFFIXES and path.name not in {"LICENSE", "NOTICE", ".gitignore"}:
            findings.append({"path": relative.as_posix(), "rule": "unreviewed_file_type"})
            continue
        try:
            text = path.read_text(encoding="utf-8")
        except (UnicodeDecodeError, OSError):
            findings.append({"path": relative.as_posix(), "rule": "unreadable_text"})
            continue
        findings.extend({"path": relative.as_posix(), **finding} for finding in scan_text(text))
    return findings


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=ROOT)
    args = parser.parse_args()
    findings = scan_tree(args.root)
    print(json.dumps({"scope": "current files only; no Git history or remote cache", "findings": findings}, ensure_ascii=False, indent=2))
    return 1 if findings else 0


if __name__ == "__main__":
    raise SystemExit(main())
