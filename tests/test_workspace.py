import csv
import hashlib
import json
from pathlib import Path
import tempfile
import unittest

from nuclear_record import workspace


class WorkspaceTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.base = Path(self.temp.name).resolve()
        self.root = workspace.initialize(self.base / "story", "虚构选题")

    def tearDown(self):
        self.temp.cleanup()

    def test_new_workspace_has_empty_review_and_collaboration_tables(self):
        schema = json.loads((workspace.REPO / "toolkit/assets/collaboration-workbook-schema.json").read_text())
        folder = self.root / "03_数据与分析/协作简版_空表"
        self.assertEqual(len(list(folder.glob("*.csv"))), 6)
        for sheet in schema["sheets"]:
            with (folder / (sheet["name"] + ".csv")).open(encoding="utf-8-sig", newline="") as stream:
                self.assertEqual(list(csv.reader(stream)), [sheet["columns"]])
        for source, target in (
            ("project-coding.csv", "03_数据与分析/逐项目编码.csv"),
            ("panel-coverage.csv", "03_数据与分析/面板可比性与缺口.csv"),
            ("chart-review.md", "04_图表制作/逐图作业与审阅.md"),
            ("comment-resolution.csv", "05_审阅与交付/批注落实.csv"),
        ):
            self.assertEqual((self.root / target).read_bytes(), (workspace.REPO / "templates" / source).read_bytes())
        self.assertTrue(all(v["status"] == "待开始" for v in json.loads((self.root / ".nr/project.json").read_text())["stages"].values()))

    def test_new_never_overwrites_and_rejects_public_repository(self):
        source = self.root / "03_数据与分析/original.csv"
        source.write_bytes(b"original bytes\n")
        before = hashlib.sha256(source.read_bytes()).hexdigest()
        with self.assertRaises(FileExistsError):
            workspace.initialize(self.root, "another title")
        with self.assertRaises(ValueError):
            workspace.initialize(workspace.REPO / "must-not-be-created", "private title")
        self.assertEqual(hashlib.sha256(source.read_bytes()).hexdigest(), before)

    def test_handoff_cannot_promote_approval_or_write_through_external_link(self):
        manifest = self.root / ".nr/project.json"
        original = manifest.read_bytes()
        target = workspace.handoff(self.root, "计算完成", "人工审阅", "尚未目视", "input-v1")
        self.assertEqual(manifest.read_bytes(), original)
        self.assertIn("尚未目视", target.read_text())
        notes = self.root / "90_过程记录"
        moved = self.root / "previous-notes"
        notes.rename(moved)
        notes.symlink_to(self.base, target_is_directory=True)
        with self.assertRaises(ValueError):
            workspace.handoff(self.root, "x", "y")

    def test_delivery_preserves_bytes_and_refuses_external_or_existing_output(self):
        original = self.root / "05_审阅与交付/PNG/example.png"
        content = b"synthetic fixture, not a PNG"
        original.write_bytes(content)
        report = workspace.delivery(self.root, [str(original.relative_to(self.root))], "05_审阅与交付/manifest-v1.json")
        data = json.loads(report.read_text())
        self.assertEqual(data["files"][0]["sha256"], hashlib.sha256(content).hexdigest())
        self.assertEqual(data["files"][0]["review_status"], "未由本工具核验")
        self.assertEqual(original.read_bytes(), content)
        with self.assertRaises(FileExistsError):
            workspace.delivery(self.root, [str(original)], str(report))
        external = self.base / "external.csv"
        external.write_text("private,unchanged\n")
        link = self.root / "external-link.csv"
        link.symlink_to(external)
        with self.assertRaises(ValueError):
            workspace.delivery(self.root, [str(link)], "05_审阅与交付/manifest-v2.json")
        self.assertFalse((self.root / "05_审阅与交付/manifest-v2.json").exists())


if __name__ == "__main__":
    unittest.main()
