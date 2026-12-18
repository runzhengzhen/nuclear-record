"""Build a standalone Skill adapter from the canonical project guides and tools."""
import argparse
import shutil
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


def build(output):
    output = Path(output).expanduser().resolve()
    if output == ROOT or ROOT in output.parents:
        raise ValueError("Build outside the source repository")
    output.mkdir(parents=True, exist_ok=False)
    adapter = ROOT / "skills/nuclear-record-workflow"
    shutil.copytree(adapter / "agents", output / "agents")
    source = (adapter / "SKILL.md").read_text()
    source = source.replace("../../handbook/", "references/").replace("../../standards/", "standards/")
    source = source.replace("../../toolkit/scripts/", "scripts/")
    (output / "SKILL.md").write_text(source)
    for folder, name in [("handbook", "references"), ("standards", "standards")]:
        shutil.copytree(ROOT / folder, output / name)
        for path in (output / name).glob("*.md"):
            text = path.read_text().replace("../handbook/", "../references/")
            text = text.replace("../toolkit/assets/", "../assets/")
            text = text.replace("../toolkit/scripts/", "../scripts/")
            text = text.replace("../toolkit/helpers/", "../helpers/")
            path.write_text(text)
    for name in ["scripts", "assets", "helpers"]:
        shutil.copytree(ROOT / "toolkit" / name, output / name,
                        ignore=shutil.ignore_patterns("__pycache__", "*.pyc", "node_modules"))
    shutil.copytree(ROOT / "templates", output / "templates")
    for name in ("LICENSE", "NOTICE"):
        shutil.copy2(ROOT / name, output / name)
    return output


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    try:
        print(build(args.output))
    except (ValueError, OSError) as exc:
        parser.exit(1, f"FAIL: {exc}\n")
