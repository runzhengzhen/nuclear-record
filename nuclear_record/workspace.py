"""Explicit local workspaces, handoff records and delivery hashes; standard library only."""
import csv
import hashlib
import json
import shutil
from datetime import datetime, timezone
from pathlib import Path


REPO = Path(__file__).resolve().parents[1]
DIRECTORIES = (
    "00_项目导航", "01_选题与写作", "02_资料与来源", "03_数据与分析",
    "04_图表制作/source", "05_审阅与交付/AI", "05_审阅与交付/PNG",
    "90_过程记录", "99_历史归档", "local-assets",
)
STAGES = ("选题", "资料与核验", "分析", "写作", "制图", "审阅", "交付")


def now():
    return datetime.now(timezone.utc).isoformat()


def outside_public_repository(path):
    path = Path(path).expanduser().resolve()
    if path == REPO or REPO in path.parents:
        raise ValueError("真实选题工作区必须位于公开项目仓库外")
    return path


def write_new(path, text):
    with path.open("x", encoding="utf-8") as out:
        out.write(text)


def initialize(directory, title):
    if not title.strip():
        raise ValueError("选题名称不能为空")
    root = outside_public_repository(directory)
    root.mkdir(parents=True, exist_ok=False)
    for name in DIRECTORIES:
        (root / name).mkdir(parents=True, exist_ok=True)
    (root / ".nr").mkdir()
    state = {"schema_version": 1, "title": title, "created_at": now(),
             "current_input": "", "next_step": "填写选题简报并指定当前输入",
             "stages": {stage: {"status": "待开始", "evidence": ""} for stage in STAGES}}
    write_new(root / ".nr/project.json", json.dumps(state, ensure_ascii=False, indent=2) + "\n")
    write_new(root / ".gitignore", "# 本地选题资料默认不进入 Git。\n*\n!.gitignore\n")
    templates = REPO / "templates"
    for source, target in (
        ("brief.md", "01_选题与写作/选题简报.md"),
        ("story-plan.md", "01_选题与写作/报道与图表规划.md"),
        ("decisions.md", "90_过程记录/决定记录.md"),
        ("review.md", "05_审阅与交付/审阅清单.md"),
        ("source-ledger.csv", "02_资料与来源/来源台账.csv"),
        ("data-dictionary.csv", "03_数据与分析/字段说明.csv"),
        ("codebook.csv", "03_数据与分析/编码方案.csv"),
        ("project-coding.csv", "03_数据与分析/逐项目编码.csv"),
        ("panel-coverage.csv", "03_数据与分析/面板可比性与缺口.csv"),
        ("chart-review.md", "04_图表制作/逐图作业与审阅.md"),
        ("comment-resolution.csv", "05_审阅与交付/批注落实.csv"),
    ):
        shutil.copyfile(templates / source, root / target)
    schema_path = REPO / "toolkit/assets/collaboration-workbook-schema.json"
    schema = json.loads(schema_path.read_text(encoding="utf-8"))
    blank_tables = root / "03_数据与分析/协作简版_空表"
    blank_tables.mkdir()
    for sheet in schema["sheets"]:
        with (blank_tables / (sheet["name"] + ".csv")).open("x", encoding="utf-8-sig", newline="") as out:
            csv.writer(out).writerow(sheet["columns"])
    job = json.loads((REPO / "toolkit/assets/chart-job.example.json").read_text())
    job.update(project_name=title, source_svg="source/chart.svg",
               output_ai="../05_审阅与交付/AI/chart-v1.ai",
               output_png="../05_审阅与交付/PNG/chart-v1.png",
               master_ai="../local-assets/logo-master.ai",
               standard_ai="../local-assets/核真录制图规范.ai",
               reference_samples=["../local-assets/成熟样图.ai"],
               data_source="../03_数据与分析/observations.csv")
    write_new(root / "04_图表制作/chart-job.json", json.dumps(job, ensure_ascii=False, indent=2) + "\n")
    write_new(root / "README.md", f"# {title}\n\n当前状态见 `.nr/project.json`。\n\n"
              "先读 `01_选题与写作/选题简报.md`，再确定本轮范围。真实资料只放本地。\n"
              "`99_历史归档` 是历史快照，`05_审阅与交付` 是当前候选交付；目录名不代表已经确认。\n"
              "此工作区没有真实数据或品牌资产，表格仅有空白结构。\n")
    return root


def load(directory):
    root = outside_public_repository(directory)
    state = json.loads((root / ".nr/project.json").read_text())
    if state.get("schema_version") != 1 or not isinstance(state.get("stages"), dict):
        raise ValueError("无法识别的选题状态格式")
    return root, state


def handoff(directory, completed, next_step, unresolved="", current_input=""):
    root, state = load(directory)
    if not next_step.strip():
        raise ValueError("请填写明确的下次继续点")
    stamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%S%fZ")
    target = local_file(root, "90_过程记录/接力_" + stamp + ".md")
    text = (f"# {state['title']} · 接力记录\n\n记录时间：{now()}\n\n"
            f"当前输入：{current_input or state.get('current_input') or '尚未指定'}\n\n"
            f"本轮完成：{completed}\n\n未解决：{unresolved or '未填写；不表示没有问题'}\n\n"
            f"下次继续：{next_step}\n\n此记录不自动改变审阅或用户确认状态。\n")
    write_new(target, text)
    return target


def local_file(root, value):
    path = Path(value).expanduser()
    if not path.is_absolute():
        path = root / path
    path = path.resolve()
    if root not in path.parents:
        raise ValueError("交付文件和清单必须位于指定本地工作区内，不能通过链接引用外部原件")
    return path


def delivery(directory, files, output):
    root, state = load(directory)
    target = local_file(root, output)
    if target.exists():
        raise FileExistsError("交付清单已存在，请用新版本文件名")
    rows = []
    seen = set()
    for name in files:
        path = local_file(root, name)
        if not path.is_file() or path in seen:
            raise ValueError("交付文件不存在或重复：" + str(name))
        seen.add(path)
        digest = hashlib.sha256()
        with path.open("rb") as stream:
            for block in iter(lambda: stream.read(1024 * 1024), b""):
                digest.update(block)
        rows.append({"path": path.relative_to(root).as_posix(), "bytes": path.stat().st_size,
                     "sha256": digest.hexdigest(), "review_status": "未由本工具核验"})
    if not rows:
        raise ValueError("至少指定一个实际交付文件")
    report = {"title": state["title"], "created_at": now(), "files": rows,
              "meaning": "仅记录指定文件的字节与哈希，不表示事实、视觉或用户终审通过"}
    write_new(target, json.dumps(report, ensure_ascii=False, indent=2) + "\n")
    return target
