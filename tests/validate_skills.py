from pathlib import Path
import re
import json

ROOT = Path(__file__).resolve().parents[1]
manifest = json.loads((ROOT / 'skills.json').read_text())
assert manifest['version'] == '0.3.0'
assert len(manifest['skills']) == len(set(manifest['skills']))
assert sorted(p.parent.name for p in (ROOT / 'skills').glob('*/SKILL.md')) == sorted(manifest['skills'])
owned = manifest['owner_rule_skills']
assert set(owned) == {n for n in manifest['skills'] if n.startswith('edward-')}
owned_refs = {
    'skills/edward-video-rules/references/' + n + '.md' for n in (
        'first-shot-playbook', 'taste-scale', 'voice-and-script', 'captions-and-labels', 'callouts-memes-cards',
        'edit-and-story', 'platforms', 'speed-and-renders', 'review-and-delivery')
} | {'skills/edward-image-rules/references/picture-rules.md', 'skills/edward-design-rules/references/interface-rules.md'}
expected = owned_refs | {'README.md', 'SOURCES.md', 'LICENSE', 'skills.json', 'tests/validate_skills.py', '.gitignore', 'coverage.json', 'video-coverage.json'} | {'skills/' + n + '/SKILL.md' for n in manifest['skills']}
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
    if name in owned:
        assert not refs and f'`{name}`' in sources
    else:
        assert refs and all(ref in sources for ref in refs)
    assert f'skills/{name}/SKILL.md' in readme
    assert all(heading in body for heading in ['## Workflow','## Example','## Finish'])
    assert not re.search(r'(?i)(sk-[a-z0-9]{20,}|ghp_[a-z0-9]{20,}|BEGIN (?:RSA |OPENSSH )?PRIVATE KEY|/Users/)', body)
print(f'{len(manifest["skills"])} skills validated; allowlisted files only')

rule_ids = []
for rel in sorted(owned_refs | {f'skills/{n}/SKILL.md' for n in owned}):
    p = ROOT / rel
    body = p.read_text()
    assert not p.is_symlink()
    assert chr(0x2014) not in body, f'Em dash in {rel}'
    assert not re.search(r'(?i)(sk-[a-z0-9]{20,}|ghp_[a-z0-9]{20,}|PRIVATE KEY|/Users/|[\w.+-]+@[\w-]+[.][a-z]{2,})', body), rel
    for link in re.findall(r'\]\((?!https://)([^)]+)\)', body):
        assert (p.parent / link).is_file(), f'Broken link in {rel}: {link}'
    for rule in re.findall(r'^### ([VID]\d+)[.] .+\n((?:- .+\n?)+)', body, re.M):
        rule_ids.append(rule[0])
        assert re.fullmatch(r'- \*\*Do:\*\* .+\n- \*\*(?:Not when|Limit):\*\* .+\n- \*\*Check:\*\* .+\n?', rule[1]), rule[0]
assert len(rule_ids) == len(set(rule_ids)), 'A rule number appears twice'
assert {r for r in rule_ids if r[0] == 'V'} == {f'V{n:02d}' for n in range(1, 104)}
print(f'{len(rule_ids)} owner rules validated; V01 to V103 each appear once')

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
