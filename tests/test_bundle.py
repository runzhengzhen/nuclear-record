from pathlib import Path
import tempfile
import unittest

from tools.build_skill_bundle import ROOT, build


class BundleTests(unittest.TestCase):
    def test_bundle_carries_same_templates_and_resolves_new_guide_resources(self):
        with tempfile.TemporaryDirectory() as temp:
            output = build(Path(temp) / "skill")
            for name in ("LICENSE", "NOTICE"):
                self.assertEqual((ROOT / name).read_bytes(), (output / name).read_bytes())
            self.assertTrue((output / "references/getting-started-with-ai.md").is_file())
            self.assertIn("references/getting-started-with-ai.md", (output / "SKILL.md").read_text())
            originals = {p.relative_to(ROOT / "templates") for p in (ROOT / "templates").rglob("*") if p.is_file()}
            packaged = {p.relative_to(output / "templates") for p in (output / "templates").rglob("*") if p.is_file()}
            self.assertEqual(originals, packaged)
            for name in originals:
                self.assertEqual((ROOT / "templates" / name).read_bytes(), (output / "templates" / name).read_bytes())
            for name in ("collaboration-workbook-schema.json", "three-level-codebook.json", "design-profiles.json", "palette-library.json"):
                self.assertEqual((ROOT / "toolkit/assets" / name).read_bytes(), (output / "assets" / name).read_bytes())
            for name in ("photoshop_mcp.mjs", "photoshop_probe.jsx", "photoshop_compose.jsx", "photoshop_patches.py", "layered_artwork.py",
                         "inspect_illustrator.jsx", "replace_illustrator_fonts.jsx", "contact_sheet.py"):
                self.assertEqual((ROOT / "toolkit/scripts" / name).read_bytes(), (output / "scripts" / name).read_bytes())
            for name in ("illustrator-inspect.example.json", "illustrator-font-map.example.json", "contact-sheet.example.json"):
                self.assertEqual((ROOT / "toolkit/assets" / name).read_bytes(), (output / "assets" / name).read_bytes())
            self.assertEqual((ROOT / "toolkit/assets/layered-artwork.example.json").read_bytes(),
                             (output / "assets/layered-artwork.example.json").read_bytes())
            for name in ("package.json", "package-lock.json"):
                self.assertEqual((ROOT / "toolkit/assets/photoshop-runtime" / name).read_bytes(),
                                 (output / "assets/photoshop-runtime" / name).read_bytes())
            guide = (output / "references/research-methods.md").read_text()
            self.assertIn("../assets/collaboration-workbook-schema.json", guide)
            self.assertIn("../templates/project-coding.csv", guide)
            helpers = list((ROOT / "toolkit/helpers").rglob("*"))
            for helper in helpers:
                if helper.is_file() and "__pycache__" not in helper.parts:
                    self.assertEqual(helper.read_bytes(), (output / "helpers" / helper.relative_to(ROOT / "toolkit/helpers")).read_bytes())
            self.assertIn("../helpers/", (output / "references/writing-and-review.md").read_text())
            before = (output / "SKILL.md").read_bytes()
            with self.assertRaises(FileExistsError):
                build(output)
            self.assertEqual((output / "SKILL.md").read_bytes(), before)


if __name__ == "__main__":
    unittest.main()
