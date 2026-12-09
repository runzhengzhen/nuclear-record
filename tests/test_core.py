import csv
import importlib.util
import io
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT/'skills/nuclear-record-workflow'


def module(name):
    spec = importlib.util.spec_from_file_location(name, SKILL/'scripts'/f'{name}.py')
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


class CoreTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)
        module('init_project').initialize(self.root/'project')
        self.project = self.root/'project'

    def tearDown(self):
        self.tmp.cleanup()

    def test_init_never_replaces_existing_project(self):
        with self.assertRaises(FileExistsError):
            module('init_project').initialize(self.project)

    def test_synthetic_data_and_sources(self):
        self.assertEqual(module('validate_dataset').validate(self.project/'data/observations.csv', self.project/'data/sources.csv'), [])

    def test_missing_cannot_be_zero_and_unknown_source_fails(self):
        p = self.project/'data/observations.csv'
        p.write_text(p.read_text().replace('EXAMPLE-02,虚构数量,', 'EXAMPLE-02,虚构数量,0').replace(',EXAMPLE,,missing', ',ABSENT,,missing'))
        errors = module('validate_dataset').validate(p, self.project/'data/sources.csv')
        self.assertTrue(any('empty value' in e for e in errors))
        self.assertTrue(any('unknown source' in e for e in errors))

    def test_duplicate_and_nonfinite_fail(self):
        p = self.project/'data/observations.csv'
        p.write_text(p.read_text().replace('EXAMPLE-02', 'EXAMPLE-01').replace(',2,项', ',NaN,项'))
        errors = module('validate_dataset').validate(p, self.project/'data/sources.csv')
        self.assertTrue(any('duplicate' in e for e in errors))
        self.assertTrue(any('finite decimal' in e for e in errors))

    def test_shared_palette_and_svg_xml(self):
        out = self.project/'source/test.svg'
        module('build_chart').build(SKILL/'assets/chart-data.example.csv', out, '甲 & 乙', '示例 <来源>')
        xml = ET.parse(out)
        bars = [x for x in xml.getroot().iter() if x.tag.endswith('rect') and x.get('height') == '42']
        self.assertEqual([b.get('width') for b in bars], ['350','875','350','875'])
        self.assertEqual([b.get('fill') for b in bars], ['#D59FAC','#914860','#9BB2D5','#436494'])
        with self.assertRaises(FileExistsError):
            module('build_chart').build(SKILL/'assets/chart-data.example.csv', out, '标题', '来源')

    def test_outside_palette_not_clamped(self):
        data = self.project/'data/bad.csv'
        data.write_text('label,series,value\n甲,常设展,6\n')
        with self.assertRaises(ValueError):
            module('build_chart').build(data, self.project/'bad.svg', '标题', '来源')

    def valid_job(self):
        job_path = self.project/'chart-job.json'
        job = json.loads(job_path.read_text())
        for field in ('source_svg','master_ai','standard_ai','data_source'):
            p = self.project/job[field]
            p.parent.mkdir(parents=True, exist_ok=True)
            p.write_text('test fixture only')
        for name in job['reference_samples']:
            (self.project/name).write_text('test fixture only')
        job_path.write_text(json.dumps(job))
        return job_path, job

    def test_preflight_stages_and_input_protection(self):
        p, job = self.valid_job()
        check = module('preflight_chart_job').validate
        self.assertEqual(check(p), [])
        self.assertTrue(check(p, 'export'))
        (self.project/job['output_ai']).write_text('fixture')
        self.assertTrue(check(p))
        self.assertEqual(check(p, 'export'), [])
        job['output_ai'] = job['master_ai']
        p.write_text(json.dumps(job))
        self.assertTrue(any('aliases' in e for e in check(p, 'export')))

    def test_preflight_requires_samples_and_disallows_overwrite(self):
        p, job = self.valid_job()
        job['reference_samples'] = []
        job['allow_overwrite'] = True
        p.write_text(json.dumps(job))
        errors = module('preflight_chart_job').validate(p)
        self.assertTrue(any('reference_samples' in e for e in errors))
        self.assertTrue(any('allow_overwrite' in e for e in errors))

    def test_collector_rejects_secret_urls_and_duplicate_ids(self):
        m = module('collect_sources')
        for url in ('file:///etc/passwd', 'https://u:p@example.org', 'https://example.org/?api_key=test'):
            with self.assertRaises(ValueError): m.validate_url(url)
        p = self.project/'duplicate.json'
        p.write_text(json.dumps([{'source_id':'X','title':'test','url':'https://example.org'}]*2))
        with self.assertRaises(ValueError): m.collect(p, self.project/'snapshot', 0)
        self.assertFalse((self.project/'snapshot').exists())

    def test_collector_preserves_bytes_and_hashes_without_network(self):
        m = module('collect_sources')
        from email.message import Message
        body = b'%PDF-1.7\nsynthetic fixture\n'
        class Response(io.BytesIO):
            url = 'https://example.org'
            headers = Message()
        Response.headers['Content-Type'] = 'application/pdf'
        with patch.object(m, 'urlopen', return_value=Response(body)):
            records = m.collect(self.project/'sources-to-fetch.json', self.project/'snapshot', 0)
        self.assertEqual((self.project/'snapshot/EXAMPLE.pdf').read_bytes(), body)
        self.assertEqual(records[0]['status'], 'downloaded_unreviewed')
        self.assertEqual(len(records[0]['sha256']), 64)
        with self.assertRaises(FileExistsError):
            m.collect(self.project/'sources-to-fetch.json', self.project/'snapshot', 0)


if __name__ == '__main__':
    unittest.main()
