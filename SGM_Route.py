#!/usr/bin/env python3
"""SGM V2.0 | Route Registry append (RR-01), standard library only.
Local, user-supplied research catalog; no external data or proof certificates bundled.
Routing ranks declared structural features. It does not prove a theorem.
"""
import argparse
import hashlib
import hmac
import json
from pathlib import Path
import subprocess
import sys

FIELDS = ('equation_type', 'domain', 'obstruction')
WEIGHTS = (4, 2, 6)
REQUIRED = ('id', *FIELDS, 'unique_step', 'verification_target', 'source')
MAX_BYTES = 32 * 1024 * 1024


def normalized(value):
    if not isinstance(value, str) or not value.strip():
        raise ValueError('expected a nonempty string')
    return ' '.join(value.casefold().split())


def validate(records):
    if not isinstance(records, list) or not records:
        raise ValueError('catalog must be a nonempty JSON array')
    ids = set()
    for record in records:
        if not isinstance(record, dict):
            raise ValueError('catalog entries must be objects')
        for field in REQUIRED:
            normalized(record.get(field))
        key = normalized(record['id'])
        if key in ids:
            raise ValueError('duplicate route identifier: ' + key)
        ids.add(key)
    return records


def load_catalog(path, expected=None):
    with Path(path).open('rb') as stream:
        raw = stream.read(MAX_BYTES + 1)
    if len(raw) > MAX_BYTES:
        raise ValueError('catalog exceeds input limit')
    digest = hashlib.sha256(raw).hexdigest()
    if expected is not None and not hmac.compare_digest(digest, expected.lower()):
        raise ValueError('catalog SHA-256 mismatch')
    return validate(json.loads(raw)), digest


def route(records, query, limit=3):
    validate(records)
    if not isinstance(limit, int) or limit < 1:
        raise ValueError('limit must be positive')
    if not isinstance(query, dict) or set(query) != set(FIELDS):
        raise ValueError('query requires equation_type, domain and obstruction')
    values = {key: normalized(query[key]) for key in FIELDS}
    ranked = []
    for record in records:
        mismatches = [key for key in FIELDS if normalized(record[key]) != values[key]]
        score = sum(weight for key, weight in zip(FIELDS, WEIGHTS) if key in mismatches)
        if score < sum(WEIGHTS):
            ranked.append((score, record['id'], mismatches, record))
    ranked.sort(key=lambda item: (item[0], normalized(item[1])))
    return {
        'mainframe': 'SGM V2.0', 'append': 'RR-01',
        'status': 'REVIEW_PENDING',
        'scope': 'structural routing only; source claims require independent verification',
        'catalog_entries': len(records),
        'candidates': [dict(id=key, distance=score, differing_features=diff,
                            unique_step=record['unique_step'],
                            verification_target=record['verification_target'],
                            source=record['source'])
                       for score, key, diff, record in ranked[:limit]],
    }


def self_test():
    import tempfile
    a = dict(id='synthetic-A', equation_type='linear', domain='real', obstruction='nonzero',
             unique_step='test step A', verification_target='test target A', source='synthetic fixture')
    b = dict(a, id='synthetic-B', obstruction='bound')
    q = {key: a[key] for key in FIELDS}
    checks = []
    result = route([b, a], q)
    checks.append(result['candidates'][0]['id'] == a['id'])
    checks.append(result['candidates'][0]['distance'] == 0)
    checks.append(result['candidates'][1]['distance'] == 6)
    checks.append(result['status'] == 'REVIEW_PENDING')
    checks.append(route([a], {key: 'unrelated' for key in FIELDS})['candidates'] == [])
    for invalid in ([a, a], [dict(a, source='')]):
        try:
            validate(invalid)
        except ValueError:
            checks.append(True)
        else:
            checks.append(False)
    with tempfile.TemporaryDirectory() as tmp:
        path = Path(tmp) / 'fixture.json'
        raw = json.dumps([a, b]).encode('utf-8')
        path.write_bytes(raw)
        digest = hashlib.sha256(raw).hexdigest()
        checks.append(load_catalog(path, digest) == ([a, b], digest))
        try:
            load_catalog(path, '0' * 64)
        except ValueError:
            checks.append(True)
        else:
            checks.append(False)
    if not all(checks):
        raise RuntimeError('route registry self-test did not pass')
    return {'checks_passed': sum(checks), 'checks_total': len(checks), 'scope': 'synthetic software controls'}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest='command', required=True)
    sub.add_parser('self-test')
    sub.add_parser('check-core', help='run the unchanged Seven Gates regression supplement')
    p = sub.add_parser('route')
    p.add_argument('--catalog', required=True)
    p.add_argument('--sha256', help='expected digest from an independently retained manifest')
    for field in FIELDS:
        p.add_argument('--' + field.replace('_', '-'), required=True)
    p.add_argument('--limit', type=int, default=3)
    args = parser.parse_args()
    try:
        if args.command == 'check-core':
            return subprocess.run([sys.executable, '-I', str(Path(__file__).resolve().with_name('SGM_Seven.py'))]).returncode
        if args.command == 'self-test':
            result = self_test()
        else:
            records, digest = load_catalog(args.catalog, args.sha256)
            result = route(records, {key: getattr(args, key) for key in FIELDS}, args.limit)
            result['catalog_sha256'] = digest
            result['expected_digest_checked'] = args.sha256 is not None
        print(json.dumps(result, ensure_ascii=False, indent=2, sort_keys=True))
        return 0
    except (ValueError, OSError, RuntimeError) as error:
        parser.exit(1, str(error) + '\n')


if __name__ == '__main__':
    sys.exit(main())
