"""Index maintained tools and reusable source without importing or executing it (standard library only)."""
import ast
import hashlib
import json
import re
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


def describe(path):
    source = path.read_text(encoding="utf-8")
    row = {"path": path.relative_to(ROOT).as_posix(),
           "sha256": hashlib.sha256(path.read_bytes()).hexdigest(),
           "language": path.suffix, "imports": [], "definitions": []}
    if path.suffix == ".py":
        tree = ast.parse(source, filename=row["path"])
        for node in ast.walk(tree):
            if isinstance(node, ast.Import):
                row["imports"].extend(alias.name for alias in node.names)
            elif isinstance(node, ast.ImportFrom):
                row["imports"].append("." * node.level + (node.module or ""))
            elif isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)):
                row["definitions"].append({"name": node.name, "line": node.lineno})
    else:
        row["imports"] = re.findall(r"(?:^import\s+([\w.]+)|require\(['\"]([^'\"]+))", source, re.M)
        row["imports"] = [a or b for a, b in row["imports"]]
        row["definitions"] = [{"name": m.group(1), "line": source.count("\n", 0, m.start()) + 1}
                              for m in re.finditer(r"\b(?:function|func)\s+(\w+)\s*\(", source)]
    row["imports"] = sorted(set(row["imports"]))
    # Search hints only: neither presence nor absence proves a runtime side effect.
    patterns = {"network_hint": r"requests\.|urlopen|fetch\(|curl |https?://",
                "write_hint": r"write_text|write_bytes|\.save\(|saveAs|exportFile|writestr|open\([^\n]*['\"]w",
                "process_hint": r"subprocess|os\.system|do shell script|child_process",
                "move_delete_hint": r"\.unlink\(|\.rmdir\(|shutil\.(?:move|rmtree)|\.remove\(|\bmv\s|\brm\s",
                "local_path_hint": r"/Users/|/Applications/|/opt/"}
    row["review_hints"] = [key for key, pattern in patterns.items() if re.search(pattern, source)]
    row["status"] = "helper_requires_inputs_and_review" if "/helpers/" in row["path"] else "maintained_core"
    return row


def main():
    extensions = {".py", ".jsx", ".jsxinc", ".js", ".cjs", ".mjs", ".swift", ".sh", ".applescript"}
    paths = sorted(p for folder in [ROOT / "toolkit/helpers", ROOT / "toolkit/scripts", ROOT / "nuclear_record"]
                   for p in folder.rglob("*") if p.is_file() and p.suffix in extensions)
    rows = [describe(p) for p in paths]
    output = ROOT / "docs/code-index.json"
    output.write_text(json.dumps({"method": "static parsing only; imports are not an installation manifest; hints are incomplete",
                                  "files": rows}, ensure_ascii=False, indent=2) + "\n")
    print(f"Indexed {len(rows)} source files without executing them")


if __name__ == "__main__":
    main()
