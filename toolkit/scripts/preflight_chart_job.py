#!/usr/bin/env python3
"""Check explicit inputs, output collisions, and required chart metadata."""
import argparse
import json
import math
from pathlib import Path


def validate(job_path, stage='import'):
    job_path = Path(job_path).resolve()
    job = json.loads(job_path.read_text(encoding='utf-8'))
    if not isinstance(job, dict):
        return ['job must be a JSON object']
    errors = []
    def path(key):
        value = job.get(key)
        if not isinstance(value, str) or not value.strip():
            errors.append(f'missing path: {key}')
            return None
        p = Path(value).expanduser()
        return (job_path.parent / p).resolve()
    inputs = {}
    for key, suffix in (('source_svg', '.svg'), ('master_ai', '.ai'), ('standard_ai', '.ai'), ('data_source', None)):
        p = path(key)
        if p:
            inputs[key] = p
            if not p.is_file(): errors.append(f'{key} missing: {p}')
            if suffix and p.suffix.lower() != suffix: errors.append(f'{key} must be {suffix}')
    refs = job.get('reference_samples')
    if not isinstance(refs, list) or not refs:
        errors.append('reference_samples must contain an actual mature sample')
    else:
        for ref in refs:
            if not isinstance(ref, str) or not ref.strip():
                errors.append('reference sample must be a nonempty path')
                continue
            p = (job_path.parent / Path(ref).expanduser()).resolve()
            inputs['sample:'+ref] = p
            if not p.is_file() or p.suffix.lower() != '.ai': errors.append(f'invalid AI sample: {ref}')
    for key in ('project_name', 'chart_name', 'logo_group_name', 'font_name', 'body_font_name', 'source_note'):
        if not isinstance(job.get(key), str) or not job[key].strip(): errors.append(f'missing field: {key}')
    if job.get('allow_overwrite', False) is not False:
        errors.append('allow_overwrite must be false; choose a new output version')
    outputs = {}
    for key, suffix in (('output_ai', '.ai'), ('output_png', '.png')):
        p = path(key)
        if not p: continue
        outputs[key] = p
        if p.suffix.lower() != suffix: errors.append(f'{key} must end in {suffix}')
        if not p.parent.is_dir(): errors.append(f'output directory missing: {p.parent}')
        if p in inputs.values(): errors.append(f'output aliases an input: {p}')
        if p.exists() and not (stage == 'export' and key == 'output_ai'):
            errors.append(f'refusing overwrite: {p}')
        if stage == 'export' and key == 'output_ai' and not p.is_file():
            errors.append('output_ai must exist for export')
    board = job.get('expected_artboard_pt')
    if not isinstance(board, dict) or not all(isinstance(board.get(k), (int, float)) and not isinstance(board[k], bool)
       and math.isfinite(board[k]) and board[k] > 0 for k in ('width', 'height')):
        errors.append('expected_artboard_pt requires finite positive width and height')
    scale = job.get('png_scale', 2)
    if not isinstance(scale, (int, float)) or isinstance(scale, bool) or not math.isfinite(scale) or not 0 < scale <= 10:
        errors.append('png_scale must be finite and in (0,10]')
    return errors


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--job', required=True, type=Path)
    parser.add_argument('--stage', choices=['import', 'export'], default='import')
    args = parser.parse_args()
    try:
        errors = validate(args.job, args.stage)
    except (ValueError, OSError, TypeError) as exc:
        parser.exit(1, f'FAIL: {exc}\n')
    for error in errors: print('FAIL:', error)
    if not errors: print('PASS: structural preflight; fonts, vector assets and visual fidelity require application review')
    raise SystemExit(bool(errors))
