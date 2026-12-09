#!/usr/bin/env python3
"""Validate observation/source links without claiming factual verification."""
import argparse
import csv
from decimal import Decimal, InvalidOperation
from pathlib import Path


def read_csv(path, fields):
    with Path(path).open(encoding='utf-8-sig', newline='') as f:
        reader = csv.DictReader(f)
        missing = set(fields) - set(reader.fieldnames or [])
        if missing:
            raise ValueError(f'{path}: missing columns {sorted(missing)}')
        return list(reader)


def validate(observations, sources):
    src = read_csv(sources, ('source_id', 'title', 'url', 'accessed_at'))
    rows = read_csv(observations, ('id', 'metric', 'value', 'unit', 'year', 'population', 'source_id', 'locator', 'status'))
    errors, seen, index = [], set(), {}
    for row in src:
        key = row['source_id']
        if not key or key in index:
            errors.append(f'duplicate or empty source_id: {key}')
        index[key] = row
        for field in ('title', 'url', 'accessed_at'):
            if not row[field].strip():
                errors.append(f'{key}: empty {field}')
    for row in rows:
        key = row['id']
        if not key or key in seen:
            errors.append(f'duplicate or empty observation id: {key}')
        seen.add(key)
        if row['source_id'] not in index:
            errors.append(f'{key}: unknown source_id {row["source_id"]}')
        status = row['status']
        if status not in ('verified', 'pending', 'missing', 'estimated', 'not_applicable'):
            errors.append(f'{key}: invalid status {status}')
        for field in ('metric', 'unit', 'year', 'population'):
            if not row[field].strip():
                errors.append(f'{key}: empty {field}')
        value = row['value'].strip()
        if status in ('missing', 'not_applicable') and value:
            errors.append(f'{key}: missing/not_applicable must have an empty value')
        if status in ('verified', 'estimated') and not value:
            errors.append(f'{key}: verified/estimated requires a numeric value')
        if value:
            try:
                if not Decimal(value).is_finite():
                    raise InvalidOperation
            except InvalidOperation:
                errors.append(f'{key}: value must be a finite decimal; retain ranges in raw_value/note')
        if status in ('verified', 'estimated') and not row['locator'].strip():
            errors.append(f'{key}: page/table/cell locator is required')
    return errors


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--observations', required=True, type=Path)
    p.add_argument('--sources', required=True, type=Path)
    args = p.parse_args()
    try:
        errors = validate(args.observations, args.sources)
    except (ValueError, OSError) as exc:
        p.exit(1, f'FAIL: {exc}\n')
    for error in errors:
        print('FAIL:', error)
    if not errors:
        print('PASS: structure and references checked; original-source review remains required')
    return bool(errors)


if __name__ == '__main__':
    raise SystemExit(main())
