import hashlib
import json
from pathlib import Path
import tempfile
import unittest

try:
    from PIL import Image
    from toolkit.scripts.photoshop_patches import build, make_patch
except ImportError:
    Image = None


@unittest.skipUnless(Image is not None, "Optional Pillow dependency is not installed")
class PhotoshopPatchTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.root = Path(self.temp.name)
        image = Image.new("RGBA", (4, 4), (0, 0, 255, 255))
        for y in range(2):
            image.putpixel((0, y), (255, 0, 0, 255))
            image.putpixel((1, y), (0, 255, 0, 255))
        image.save(self.root / "base.png")
        self.spec = {"donor_box_px": [0, 0, 2, 2], "target_box_px": [2, 0, 4, 2],
                     "polygon_px": [[2, 0], [4, 0], [4, 2], [2, 2]], "mirror": True,
                     "feather_px": 0, "output_png": "overlay.png"}
        self.job = {"source_image": "base.png", "patches": [self.spec], "output_preview": "preview.png"}
        self.path = self.root / "job.json"
        self.path.write_text(json.dumps(self.job))

    def tearDown(self):
        self.temp.cleanup()

    def test_mirrored_pixels_transparency_and_original_bytes_are_preserved(self):
        digest = hashlib.sha256((self.root / "base.png").read_bytes()).hexdigest()
        result = build(self.path)
        self.assertEqual(result["review_status"], "not_visually_reviewed")
        with Image.open(self.root / "overlay.png") as image:
            self.assertEqual(image.getpixel((2, 0)), (0, 255, 0, 255))
            self.assertEqual(image.getpixel((3, 0)), (255, 0, 0, 255))
            self.assertEqual(image.getpixel((0, 0))[3], 0)
            self.assertEqual(image.getpixel((3, 3))[3], 0)
        with Image.open(self.root / "preview.png") as image:
            self.assertEqual(image.getpixel((0, 0)), (255, 0, 0, 255))
            self.assertEqual(image.getpixel((2, 0)), (0, 255, 0, 255))
        self.assertEqual(hashlib.sha256((self.root / "base.png").read_bytes()).hexdigest(), digest)

    def test_existing_or_duplicate_outputs_fail_before_any_image_is_written(self):
        (self.root / "preview.png").write_bytes(b"keep")
        with self.assertRaises(FileExistsError):
            build(self.path)
        self.assertFalse((self.root / "overlay.png").exists())
        self.assertEqual((self.root / "preview.png").read_bytes(), b"keep")
        self.job["output_preview"] = "overlay.png"
        self.path.write_text(json.dumps(self.job))
        with self.assertRaises(ValueError):
            build(self.path)
        self.assertFalse((self.root / "overlay.png").exists())

    def test_out_of_canvas_boxes_and_nonfinite_feather_are_rejected(self):
        with Image.open(self.root / "base.png") as image:
            for change in ({"donor_box_px": [-1, 0, 2, 2]}, {"feather_px": float("nan")}):
                spec = dict(self.spec, **change)
                with self.assertRaises(ValueError):
                    make_patch(image, spec)


if __name__ == "__main__":
    unittest.main()
