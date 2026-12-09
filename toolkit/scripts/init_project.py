#!/usr/bin/env python3
"""Initialize a new local job without copying brand assets or replacing any files."""
import argparse
from pathlib import Path
import shutil


def initialize(root):
    root = Path(root)
    root.mkdir(parents=True, exist_ok=False)
    for name in ('raw', 'data', 'source', 'deliverables', 'review', 'local-assets'):
        (root/name).mkdir()
    assets = Path(__file__).resolve().parents[1] / 'assets'
    for name, dest in (('chart-job.example.json', 'chart-job.json'),
                       ('observations.example.csv', 'data/observations.csv'),
                       ('sources.example.csv', 'data/sources.csv'),
                       ('sources-to-fetch.example.json', 'sources-to-fetch.json')):
        shutil.copyfile(assets/name, root/dest)
    (root/'BRIEF.md').write_text('选题：\n比较对象与时间：\n需要回答的问题：\n来源与分母：\n本轮交付范围：\n\n表格当前为虚构示例；替换并核验后再制图。\n', encoding='utf-8')
    (root/'.gitignore').write_text('local-assets/\nraw/\n*.local.*\n', encoding='utf-8')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('directory', type=Path)
    args = parser.parse_args()
    try:
        initialize(args.directory)
    except OSError as exc:
        parser.exit(1, f'FAIL: {exc}\n')
    print('Project created with synthetic sample data; supply verified sources and licensed brand assets')
