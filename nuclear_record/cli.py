"""A project CLI; existing chart and evidence tools remain independently callable."""
import argparse
import json
import shutil
import subprocess
import sys

from . import __version__
from . import workspace


FORWARD = {"collect": "collect_sources.py", "check-data": "validate_dataset.py",
           "chart": "build_chart.py", "preflight": "preflight_chart_job.py"}


def main(argv=None):
    argv = list(sys.argv[1:] if argv is None else argv)
    if argv and argv[0] in FORWARD:
        script = workspace.REPO / "toolkit/scripts" / FORWARD[argv[0]]
        return subprocess.run([sys.executable, str(script), *argv[1:]]).returncode
    parser = argparse.ArgumentParser(description="核真录：选题、研究、写作、制图与交接项目")
    parser.add_argument("--version", action="version", version=__version__)
    commands = parser.add_subparsers(dest="command", required=True)
    p = commands.add_parser("new", help="在公开仓库外新建本地选题工作区")
    p.add_argument("directory")
    p.add_argument("--title", required=True)
    p = commands.add_parser("status", help="只读当前选题状态；不扫描其他目录")
    p.add_argument("directory")
    p = commands.add_parser("handoff", help="另存接力记录，不改变确认状态")
    p.add_argument("directory")
    p.add_argument("--done", required=True)
    p.add_argument("--next", required=True)
    p.add_argument("--unresolved", default="")
    p.add_argument("--input", default="")
    p = commands.add_parser("delivery", help="为指定本地文件生成新版本哈希清单")
    p.add_argument("directory")
    p.add_argument("files", nargs="+")
    p.add_argument("--output", default="05_审阅与交付/delivery-manifest.json")
    commands.add_parser("doctor", help="只读检查本机工具位置，不打开应用或安装依赖")
    for name in FORWARD:
        commands.add_parser(name, help="转交核心工具；使用该命令 --help 查看参数")
    args = parser.parse_args(argv)
    try:
        if args.command == "new":
            print(workspace.initialize(args.directory, args.title))
        elif args.command == "status":
            _, state = workspace.load(args.directory)
            print(json.dumps(state, ensure_ascii=False, indent=2))
        elif args.command == "handoff":
            print(workspace.handoff(args.directory, args.done, getattr(args, "next"), args.unresolved, args.input))
        elif args.command == "delivery":
            print(workspace.delivery(args.directory, args.files, args.output))
        elif args.command == "doctor":
            print(json.dumps({"python": sys.version.split()[0], "project_version": __version__,
                              "tools": {name: shutil.which(name) for name in ("osascript", "node", "swift", "pdftotext")},
                              "illustrator": "未操作应用；安装版本、字体与连接需另行核对",
                              "mcp": "未自动连接；本项目未附已验证的 Illustrator MCP 服务器"}, ensure_ascii=False, indent=2))
    except (OSError, ValueError, KeyError) as exc:
        parser.exit(1, f"FAIL: {exc}\n")
    return 0
