"""Exercise preserved historical helpers on plain paragraphs, without opening DOCX."""
import importlib.util
from pathlib import Path
import unittest

try:
    from lxml import etree as E
except ImportError:
    E = None


@unittest.skipIf(E is None, "historical excerpt needs optional lxml")
class HistoricalRevisionTests(unittest.TestCase):
    def test_plain_text_accept_reject_and_styles(self):
        path = Path(__file__).resolve().parents[1] / "toolkit/history/document-review/revision_helpers_excerpt.py"
        spec = importlib.util.spec_from_file_location("excerpt", path)
        m = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(m)
        p = E.fromstring(f'''<w:p xmlns:w="{m.W}"><w:pPr/><w:r><w:rPr><w:b/></w:rPr><w:t>原来的</w:t></w:r><w:r><w:rPr><w:i/></w:rPr><w:t>中文文本。</w:t></w:r></w:p>''')
        m.ps = [p, p]
        m.rid = 500
        old = m.text(p)
        new = "原来的中文新文本。 另加说明"
        m.replace(p, new, 0)
        def view(accepted):
            bits = []
            for child in p:
                if child.tag == m.qn("pPr"):
                    continue
                if child.tag == m.qn("del") and accepted:
                    continue
                if child.tag == m.qn("ins") and not accepted:
                    continue
                bits.extend(child.xpath('.//w:t/text()|.//w:delText/text()', namespaces=m.NS))
            return ''.join(bits)
        self.assertEqual(view(True), new)
        self.assertEqual(view(False), old)
        self.assertEqual(p[0].tag, m.qn("pPr"))
        self.assertIsNotNone(p.find('w:r/w:rPr/w:b', m.NS))
        self.assertTrue(p.xpath('.//w:rPr/w:i', namespaces=m.NS))
        ids = p.xpath('.//w:ins/@w:id|.//w:del/@w:id', namespaces=m.NS)
        self.assertEqual(len(ids), len(set(ids)))
        self.assertTrue(all(int(i) >= 500 for i in ids))
        self.assertEqual(m.changes[0]["before"], old)
        self.assertEqual(m.changes[0]["after"], new)
        snapshot = m.serial(p)
        self.assertTrue(snapshot.startswith(b'<?xml'))


if __name__ == "__main__":
    unittest.main()
