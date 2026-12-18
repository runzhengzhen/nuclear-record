from pathlib import Path
import tempfile
import unittest

from tools.check_privacy import scan_text, scan_tree


class PrivacyTests(unittest.TestCase):
    def test_reports_locations_without_echoing_sensitive_values(self):
        private_path = "/" + "Users" + "/demo/private.txt"
        private_email = "person" + "@" + "mail.invalid"
        token = "gh" + "p_" + "x" * 25
        findings = scan_text("\n".join([private_path, private_email, token]))
        self.assertEqual({f["rule"] for f in findings}, {"personal_home_path", "personal_contact", "credential"})
        self.assertEqual([f["line"] for f in findings], [1, 3, 2])
        self.assertTrue(all(set(f) == {"rule", "line"} for f in findings))

    def test_reserved_example_contact_and_generic_paths_are_allowed(self):
        self.assertEqual(scan_text("p@example.org /path/to/input /Applications/Editor.app"), [])

    def test_non_text_and_symlinks_fail_closed(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            (root / "bundle.zip").write_bytes(b"not a reviewed text file")
            (root / "outside.md").symlink_to(root.parent / "unavailable.md")
            findings = scan_tree(root)
            self.assertEqual({f["rule"] for f in findings}, {"unreviewed_file_type", "symlink_requires_review"})

    def test_detects_private_inventory_without_requiring_secret_pattern(self):
        key = "record" + "_sha256"
        self.assertEqual(scan_text('{"' + key + '": "fingerprint"}'), [{"rule": "private_inventory", "line": 1}])

    def test_reviewed_image_path_does_not_allow_replacement_bytes(self):
        with tempfile.TemporaryDirectory() as temp:
            image = Path(temp) / "docs/assets/nuclear-record-hero.png"
            image.parent.mkdir(parents=True)
            image.write_bytes(b"different image needs review")
            self.assertEqual(scan_tree(Path(temp)), [{
                "path": "docs/assets/nuclear-record-hero.png", "rule": "image_requires_review",
            }])


if __name__ == "__main__":
    unittest.main()
