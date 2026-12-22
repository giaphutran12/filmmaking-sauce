from pathlib import Path
import re
import json

ROOT = Path(__file__).resolve().parents[1]
manifest = json.loads((ROOT / 'skills.json').read_text())
assert manifest['version'] == '0.2.0'
assert len(manifest['skills']) == len(set(manifest['skills']))
assert sorted(p.parent.name for p in (ROOT / 'skills').glob('*/SKILL.md')) == sorted(manifest['skills'])
expected = {'README.md', 'SOURCES.md', 'LICENSE', 'skills.json', 'tests/validate_skills.py', '.gitignore', 'coverage.json', 'video-coverage.json'} | {'skills/' + n + '/SKILL.md' for n in manifest['skills']}
actual = {str(p.relative_to(ROOT)) for p in ROOT.rglob('*') if p.is_file() and '.git' not in p.relative_to(ROOT).parts and '__pycache__' not in p.relative_to(ROOT).parts}
assert actual == expected, f'Unexpected files: {actual ^ expected}'
sources = (ROOT / 'SOURCES.md').read_text()
readme = (ROOT / 'README.md').read_text()
for name in manifest['skills']:
    p = ROOT / 'skills' / name / 'SKILL.md'
    body = p.read_text()
    assert re.fullmatch(r'[a-z0-9-]{1,64}', name)
    assert not p.is_symlink()
    match = re.match(r'^---\nname: (.+)\ndescription: (.+)\n---\n', body)
    assert match and match[1] == name
    assert json.loads(match[2]).strip()
    refs = re.findall(r'https://omgadrian[.]beehiiv[.]com/p/[a-z0-9-]+', body)
    assert refs and all(ref in sources for ref in refs)
    assert f'skills/{name}/SKILL.md' in readme
    assert all(heading in body for heading in ['## Workflow','## Example','## Finish'])
    assert not re.search(r'(?i)(sk-[a-z0-9]{20,}|ghp_[a-z0-9]{20,}|BEGIN (?:RSA |OPENSSH )?PRIVATE KEY|/Users/)', body)
print(f'{len(manifest["skills"])} skills validated; allowlisted files only')

coverage = json.loads((ROOT / 'coverage.json').read_text())
assert len(coverage['issues']) == 121
assert len({x['url'] for x in coverage['issues']}) == 121
assert sum(x['status'] != 'blocked-text' for x in coverage['issues']) == 120
assert all(x['note'] and x['status'] for x in coverage['issues'])
assert all(set(x['skills']).issubset(set(manifest['skills'])) for x in coverage['issues'])
video = json.loads((ROOT / 'video-coverage.json').read_text())
assert all(x['status'] in ('metadata-only','target-unavailable') for x in video['links'])
assert len({x['url'] for x in video['links']}) == len(video['links'])
print('All 121 newsletter dispositions and video link statuses validated')
