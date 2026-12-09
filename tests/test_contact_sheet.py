import importlib.util
import json
from pathlib import Path
import tempfile
import unittest

try:
    from PIL import Image
except ImportError:
    Image = None


ROOT = Path(__file__).resolve().parents[1]
if Image:
    spec = importlib.util.spec_from_file_location("contact_sheet", ROOT / "toolkit/scripts/contact_sheet.py")
    sheets = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(sheets)


@unittest.skipUnless(Image, "Optional Pillow dependency is not installed")
class ContactSheetTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        fonts = [Path('/System/Library/Fonts/Supplemental/Arial.ttf'),
                 Path('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf')]
        font = next((p for p in fonts if p.is_file()), None)
        if font is None:
            self.skipTest("No local test font; fonts are not distributed")
        image = Image.new('RGBA', (40,20), (255,0,0,128))
        image.save(self.root/'a.png')
        Image.new('RGB',(30,60),'blue').save(self.root/'b.png')
        self.before = {p.name:p.read_bytes() for p in self.root.glob('*.png')}
        self.config = {'columns':2,'cell_width':100,'cell_height':100,'padding':5,
            'label_height':20,'font_path':str(font),'font_size':12,'background':'#FFFFFF',
            'text_color':'#222222','images':[{'path':'a.png','label':'A','reason':'synthetic'},
            {'path':'b.png','label':'B'}]}

    def build(self):
        job = self.root/'job.json'
        job.write_text(json.dumps(self.config))
        return sheets.build(job,self.root/'out')

    def test_order_aspect_ratio_alpha_and_source_preservation(self):
        out = self.build()
        manifest = json.loads((out/'selection.json').read_text())
        self.assertEqual([x['label'] for x in manifest['items']],['A','B'])
        self.assertEqual(manifest['items'][0]['thumbnail_rect_px'],[30,5,70,25])
        self.assertEqual(manifest['items'][1]['thumbnail_rect_px'],[135,5,165,65])
        with Image.open(out/'overview.png') as im:
            self.assertEqual(im.size,(200,100))
            self.assertEqual(im.getpixel((35,10)),(255,127,127))
            self.assertEqual(im.getpixel((140,10)),(0,0,255))
        self.assertEqual(self.before,{p.name:p.read_bytes() for p in self.root.glob('*.png')})
        original = (out/'overview.png').read_bytes()
        with self.assertRaises(FileExistsError):
            self.build()
        self.assertEqual(original,(out/'overview.png').read_bytes())

    def test_late_invalid_image_or_label_writes_nothing(self):
        self.config['images'][1]['path']='missing.png'
        with self.assertRaises(FileNotFoundError):
            self.build()
        self.assertFalse((self.root/'out').exists())
        self.config['images'][1]['path']='b.png'
        self.config['images'][1]['label']='too long '*30
        with self.assertRaisesRegex(ValueError,'does not fit'):
            self.build()
        self.assertFalse((self.root/'out').exists())


if __name__ == '__main__':
    unittest.main()
