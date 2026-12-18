import importlib.util
import json
from pathlib import Path
import tempfile
import unittest
import xml.etree.ElementTree as ET

try:
    from PIL import Image
except ImportError:
    Image = None


ROOT = Path(__file__).resolve().parents[1]
if Image:
    spec = importlib.util.spec_from_file_location("layered_artwork", ROOT / "toolkit/scripts/layered_artwork.py")
    artwork = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(artwork)


@unittest.skipUnless(Image, "Optional Pillow dependency is not installed")
class ArtworkTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.job = self.root / "job.json"
        image = Image.new("RGBA", (120, 80))
        image.putpixel((30, 20), (255, 0, 0, 128))
        image.putpixel((31, 20), (0, 0, 255, 255))
        image.save(self.root / "layer.png")
        self.original = (self.root / "layer.png").read_bytes()
        self.config = {"width": 120, "height": 80, "background": "#FFFFFF",
                       "layers": [{"name": "透明层😀", "path": "layer.png"}]}

    def run_export(self):
        self.job.write_text(json.dumps(self.config), encoding="utf-8")
        return artwork.export(self.job, self.root / "delivery")

    def test_psd_composite_and_layers_decoded_by_pillow(self):
        output = self.run_export()
        with Image.open(output / "artwork.png") as png, Image.open(output / "artwork.psd") as psd:
            self.assertEqual(psd.size, (120, 80))
            self.assertEqual(psd.convert("RGB").tobytes(), png.convert("RGB").tobytes())
            self.assertEqual(psd.n_frames, 2)
            self.assertEqual(psd.layers[0][2], (30, 20, 32, 21))
        # Decode each layer before loading a merged RGB buffer; Pillow cannot
        # reuse that buffer for subsequent RGBA layers.
        with Image.open(output / "artwork.psd") as psd:
            psd.seek(2)
            self.assertEqual(psd.getpixel((0, 0)), (255, 255, 255, 255))
        with Image.open(output / "artwork.psd") as psd:
            psd.seek(2)
            psd.seek(1)
            self.assertEqual(psd.getpixel((30, 20)), (255, 0, 0, 128))
        # Pillow ignores Unicode names; check that their UTF-16 block is present.
        data = (output / "artwork.psd").read_bytes()
        self.assertIn("透明层😀".encode("utf-16-be"), data)
        self.assertEqual((self.root / "layer.png").read_bytes(), self.original)
        before = {p.name: p.read_bytes() for p in output.iterdir()}
        with self.assertRaises(FileExistsError):
            self.run_export()
        self.assertEqual(before, {p.name: p.read_bytes() for p in output.iterdir()})

    def test_native_svg_text_and_font_record(self):
        candidates = [Path("/System/Library/Fonts/Supplemental/Arial.ttf"),
                      Path("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf")]
        font = next((p for p in candidates if p.is_file()), None)
        if font is None:
            self.skipTest("No local test font available; fonts are not bundled")
        self.config["texts"] = [{"name": "Title", "text": "A & <B>", "x": 4, "y": 5,
            "size": 12, "font_path": str(font), "font_family": 'Test "Family"',
            "color": "#222222"}]
        output = self.run_export()
        root = ET.parse(output / "artwork.svg").getroot()
        text = root.find("{http://www.w3.org/2000/svg}text")
        self.assertEqual(text.text, "A & <B>")
        self.assertEqual(text.attrib["font-family"], 'Test "Family"')
        image = root.find("{http://www.w3.org/2000/svg}image")
        self.assertTrue(image.attrib["href"].startswith("data:image/png;base64,"))
        manifest = json.loads((output / "manifest.json").read_text())
        self.assertEqual(manifest["layer_names"], ["Background", "透明层😀", "Title"])
        self.assertEqual(manifest["typography"][0]["font_file"], font.name)
        self.assertNotIn(str(self.root), (output / "manifest.json").read_text())
        self.assertNotIn(str(font.parent), (output / "manifest.json").read_text())

    def test_invalid_jobs_write_nothing(self):
        invalids = [
            {"width": True}, {"background": "transparent"},
            {"layers": [{"name": "Background", "path": "layer.png"}]},
            {"width": 121},
            {"texts": [{"name": "Title", "text": "Oops", "x": 0, "y": 0, "size": 10,
                        "font_path": "absent.ttf", "font_family": "Absent", "color": "#000000"}]},
        ]
        for changes in invalids:
            with self.subTest(changes=changes):
                config = self.config | changes
                self.job.write_text(json.dumps(config))
                with self.assertRaises((ValueError, FileNotFoundError)):
                    artwork.export(self.job, self.root / "delivery")
                self.assertFalse((self.root / "delivery").exists())

    def test_optional_outline_and_shadow_preserve_source(self):
        image = Image.new("RGBA", (20, 20))
        image.putpixel((10, 10), (255, 0, 0, 255))
        styled = artwork.sticker(image, {"outline_px": 1, "outline_color": "#FFFFFF",
            "shadow_blur_px": 0, "shadow_color": "#000000", "shadow_opacity_percent": 50,
            "shadow_dx": 3, "shadow_dy": 0})
        self.assertEqual(styled.getpixel((10, 10)), (255, 0, 0, 255))
        self.assertEqual(styled.getpixel((9, 10)), (255, 255, 255, 255))
        self.assertEqual(styled.getpixel((14, 10)), (0, 0, 0, 128))
        self.assertEqual(image.getchannel("A").getbbox(), (10, 10, 11, 11))


if __name__ == "__main__":
    unittest.main()
