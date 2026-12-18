#!/usr/bin/env python3
"""Archive explicitly listed public URLs with hashes; never overwrite a snapshot."""
import argparse
import hashlib
import json
from datetime import datetime, timezone
from pathlib import Path
import re
import time
from urllib.parse import urlsplit, parse_qsl
from urllib.request import Request, urlopen


def validate_url(url):
    p = urlsplit(url)
    if p.scheme not in ('http', 'https') or not p.hostname or p.username or p.password:
        raise ValueError('only public HTTP(S) URLs without embedded credentials are accepted')
    if any(re.search(r'token|secret|password|api.?key|signature|auth|session|cookie', k, re.I)
           for k, _ in parse_qsl(p.query)):
        raise ValueError('credential-bearing URL must not be archived')


def collect(manifest, output, delay=1.0):
    if delay < 0:
        raise ValueError('delay must be non-negative')
    rows = json.loads(Path(manifest).read_text(encoding='utf-8'))
    if not isinstance(rows, list) or not rows:
        raise ValueError('manifest must be a non-empty array')
    seen = set()
    for row in rows:
        sid = row['source_id']
        if not re.fullmatch(r'[A-Za-z0-9_-]+', sid) or sid in seen:
            raise ValueError('source_id must be unique and filesystem-safe')
        seen.add(sid)
        validate_url(row['url'])
        if not row.get('title'):
            raise ValueError('title is required')
    output = Path(output)
    output.mkdir(parents=True, exist_ok=False)
    result = []
    for row in rows:
        record = dict(row, accessed_at=datetime.now(timezone.utc).isoformat(), status='failed')
        for attempt in range(3):
            try:
                req = Request(row['url'], headers={'User-Agent': 'NuclearRecordResearch/1.0'})
                with urlopen(req, timeout=30) as response:
                    validate_url(response.url)
                    body = response.read(50 * 1024 * 1024 + 1)
                    if len(body) > 50 * 1024 * 1024:
                        raise ValueError('source exceeds 50 MiB; download separately')
                    mime = response.headers.get_content_type()
                    suffix = '.pdf' if body.startswith(b'%PDF-') else '.html' if mime == 'text/html' else '.bin'
                    dest = output / (row['source_id'] + suffix)
                    with dest.open('xb') as f:
                        f.write(body)
                    record.update(status='downloaded_unreviewed', content_type=mime,
                                  final_url=response.url, local_path=dest.name,
                                  bytes=len(body), sha256=hashlib.sha256(body).hexdigest())
                    record.pop('error', None)
                break
            except Exception as exc:
                record['error'] = str(exc)
                if attempt < 2:
                    time.sleep(delay * (attempt + 1))
        result.append(record)
        (output / 'manifest.json').write_text(json.dumps(result, ensure_ascii=False, indent=2), encoding='utf-8')
        time.sleep(delay)
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('manifest', type=Path)
    parser.add_argument('--output', required=True, type=Path)
    parser.add_argument('--delay', type=float, default=1.0)
    args = parser.parse_args()
    try:
        rows = collect(args.manifest, args.output, args.delay)
    except (OSError, ValueError, KeyError, TypeError) as exc:
        parser.exit(1, f'FAIL: {exc}\n')
    ok = sum(r['status'] == 'downloaded_unreviewed' for r in rows)
    print(f'Downloaded {ok}/{len(rows)}; contents still require review')
    return 0 if ok == len(rows) else 1


if __name__ == '__main__':
    raise SystemExit(main())
